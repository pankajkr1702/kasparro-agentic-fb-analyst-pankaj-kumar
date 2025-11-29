"""Workflow orchestration for the agentic analysis system."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from datetime import datetime, UTC
from typing import Dict, Any, Optional

# Add parent directory to path for imports
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.utils import load_csv, resolve_data_path, generate_data_summary
from src.agents import planner as planner_agent
from src.agents import data_agent
from src.agents import insight_agent
from src.agents import evaluator as evaluator_agent
from src.agents import creative_generator
from src.agents import llm as llm_agent


def _log_event(log_file, event_type: str, data: Dict[str, Any]):
    """Log event to JSONL file."""
    log_entry = {
        "timestamp": datetime.now(UTC).isoformat(),
        "event_type": event_type,
        "data": data,
    }
    log_file.write(json.dumps(log_entry) + "\n")
    log_file.flush()


def orchestrate_analysis(
    task: str,
    config: Dict[str, Any],
    csv_path: Optional[Path] = None,
    log_file = None
) -> Dict[str, Any]:
    """
    Orchestrate the complete analysis workflow.
    
    Args:
        task: User query/question
        config: Configuration dictionary
        csv_path: Optional CSV path (if None, will resolve from config)
        log_file: Optional file handle for logging
    
    Returns:
        Dictionary with all analysis results
    """
    # Resolve data path if not provided
    if csv_path is None:
        use_sample = bool(config.get("use_sample_data", True))
        paths = config.get("paths", {})
        csv_path = resolve_data_path(
            use_sample=use_sample,
            sample_path=paths.get("sample_csv", "data/synthetic_fb_ads_undergarments.csv"),
            env_var=paths.get("data_csv_env", "DATA_CSV"),
        )
    
    if csv_path is None:
        raise ValueError("No CSV path resolved. Set DATA_CSV or enable sample data.")
    
    # Load data
    load_result = load_csv(csv_path)
    df = load_result.df
    
    if log_file:
        _log_event(log_file, "session_start", {
            "task": task,
            "csv_path": str(csv_path),
            "rows": len(df),
            "columns": list(df.columns),
        })
    
    # Generate data summary for planner
    data_summary = generate_data_summary(df, top_n=5)
    
    # Step 1: Planning
    plan = planner_agent.plan(task, config, data_summary=data_summary)
    
    if log_file:
        _log_event(log_file, "planner_complete", {
            "plan": plan,
            "plan_source": plan.get("plan_source", "unknown"),
        })
    
    # Step 2: Data Analysis
    overview = data_agent.compare_overview(df, plan["time_window_days"])
    segments = data_agent.multi_segment_compare(df, plan["time_window_days"], plan["segment_dims"])
    
    # Step 3: Insight Generation
    insights = insight_agent.generate_insights(overview, segments, plan)
    
    if log_file:
        _log_event(log_file, "insight_generation_complete", {
            "total_insights": len(insights),
            "overview_metrics": overview.get("current", {}),
        })
    
    # Step 4: Evaluation
    confidence_min = float(config.get("confidence_min", 0.6))
    eval_result = evaluator_agent.evaluate_insights(
        insights, confidence_min, segments=segments, enable_reflection=True
    )
    
    validated_insights = eval_result.get("validated", [])
    needs_retry = eval_result.get("needs_retry", [])
    eval_summary = eval_result.get("summary", {})
    
    if log_file:
        _log_event(log_file, "evaluation_complete", {
            "total_insights": eval_summary.get("total", 0),
            "validated": eval_summary.get("validated", 0),
            "low_confidence": eval_summary.get("low_confidence", 0),
            "avg_confidence": eval_summary.get("avg_confidence", 0),
            "needs_retry": len(needs_retry),
        })
    
    # Step 5: Creative Generation
    creatives = creative_generator.generate_creatives(
        segments, overview=overview, validated_insights=validated_insights
    )
    
    if log_file:
        _log_event(log_file, "creative_generation_complete", {
            "creatives_generated": len(creatives),
        })
    
    # Step 6: Optional LLM Narrative
    llm_cfg = config.get("llm", {})
    llm_provider = str(llm_cfg.get("provider", "")).lower()
    llm_model = str(llm_cfg.get("model", "gpt-4o-mini"))
    narrative = None
    
    if llm_provider == "openai":
        narrative = llm_agent.generate_narrative(overview, segments, plan, model=llm_model)
        if log_file:
            if narrative:
                _log_event(log_file, "llm_narrative_complete", {
                    "model": llm_model,
                    "provider": llm_provider,
                    "success": True,
                })
            else:
                _log_event(log_file, "llm_narrative_failed", {
                    "model": llm_model,
                    "provider": llm_provider,
                    "success": False,
                })
    
    if log_file:
        _log_event(log_file, "session_complete", {
            "total_insights": len(validated_insights),
            "total_creatives": len(creatives),
        })
    
    return {
        "task": task,
        "rows": len(df),
        "columns": list(df.columns),
        "plan": plan,
        "overview": overview,
        "segments": segments,
        "insights": validated_insights,
        "insights_evaluation": eval_result,
        "creatives": creatives,
        "llm_narrative": narrative,
        "needs_retry": needs_retry,
    }

