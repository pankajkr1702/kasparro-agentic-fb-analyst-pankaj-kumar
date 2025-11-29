# Kasparro — Agentic Facebook Performance Analyst

An intelligent agentic system that analyzes Facebook ad performance, diagnoses issues, and generates actionable insights with creative recommendations.

## Quick Start

### Prerequisites
- Python 3.10 or higher
- Virtual environment (recommended)

### Installation

```bash
# Check Python version
python -V  # should be >= 3.10

# Create and activate virtual environment
python -m venv .venv
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Environment Setup

Create a `.env` file in the project root (optional but recommended):

```bash
# For OpenAI LLM features (optional)
OPENAI_API_KEY=your_api_key_here

# For custom data path (optional)
DATA_CSV=/path/to/your/fb_ads_data.csv

```

### Run Analysis

**Exact CLI Command:**
```bash
python src/run.py "Analyze ROAS drop in last 7 days"
```

**Alternative ways to run:**
```bash
# As Python module
python -m src.run "Analyze ROAS drop in last 7 days"

# Using Makefile
make run

# Direct script execution
python src/run.py analyze "Analyze ROAS drop in last 7 days"
```

## Data Setup

### Option 1: Use Sample Data (Default)
The system uses `data/synthetic_fb_ads_undergarments.csv` by default (if `use_sample_data: true` in config).

### Option 2: Use Custom Data
1. Place your CSV file anywhere on your system
2. Set environment variable:
   ```bash
   export DATA_CSV=/path/to/your/fb_ads_data.csv  # Linux/Mac
   set DATA_CSV=C:\path\to\your\synthetic_fb_ads_undergarments.csv.csv    # Windows
   ```
3. Set `use_sample_data: false` in `config/config.yaml`

### Expected CSV Format
Your CSV should include these columns:
- `date` (YYYY-MM-DD format)
- `campaign_name`
- `adset_name`
- `spend`, `impressions`, `clicks`, `purchases`, `revenue`
- `creative_type`, `creative_message`
- `audience_type`
- `platform`
- `country`

See `data/README.md` for more details.

## Configuration

Edit `config/config.yaml` to customize behavior:

```yaml
# Basic settings
python: "3.10"
random_seed: 42
confidence_min: 0.6          # Minimum confidence threshold for insights
use_sample_data: true        # Use sample data vs environment variable

# Analysis windows
time_windows: [7, 14, 28]   # Days for period comparison

# Segments to analyze
segment_dims:
  - campaign_name
  - adset_name
  - country
  - platform
  - creative_type
  - audience_type

# LLM settings (optional)
llm:
  provider: openai
  model: gpt-4o-mini
  temperature: 0.2
  use_llm_planner: true      # Enable LLM-based planning
  max_retries: 2
  timeout_seconds: 10

# Planner configuration
planner:
  problem_types:             # Extensible list
    - roas_drop
    - revenue_decline
    - cpa_spike
    - ctr_decline
    - performance_issue
    - budget_allocation
    - creative_performance
    - audience_quality
    - seasonal_analysis
  allow_custom_problem_types: true
```

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                         User Query                               │
│              "Analyze ROAS drop in last 7 days"                 │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Orchestrator (run.py)                        │
│              Coordinates agent workflow execution                │
└────────────────────────────┬────────────────────────────────────┘
                             │
        ┌────────────────────┼────────────────────┐
        │                    │                    │
        ▼                    ▼                    ▼
┌───────────────┐   ┌───────────────┐   ┌───────────────┐
│ Planner Agent │   │  Data Agent   │   │ Insight Agent │
│               │   │               │   │               │
│ • Classifies  │   │ • Loads CSV   │   │ • Generates   │
│   problem     │   │ • Compares    │   │   hypotheses  │
│ • Generates   │   │   periods     │   │ • Adds        │
│   hypotheses  │   │ • Segments    │   │   reasoning   │
│ • Decomposes  │   │   analysis    │   │ • Prioritizes │
│   subtasks    │   │               │   │   by impact   │
└───────┬───────┘   └───────┬───────┘   └───────┬───────┘
        │                    │                    │
        └────────────────────┼────────────────────┘
                             │
                             ▼
                    ┌───────────────┐
                    │ Evaluator     │
                    │ Agent         │
                    │               │
                    │ • Validates   │
                    │   insights    │
                    │ • Cross-checks│
                    │   numbers     │
                    │ • Flags low   │
                    │   confidence  │
                    └───────┬───────┘
                            │
                            ▼
                    ┌───────────────┐
                    │ Creative      │
                    │ Generator     │
                    │               │
                    │ • Identifies  │
                    │   low-CTR     │
                    │ • Generates   │
                    │   creatives   │
                    └───────┬───────┘
                            │
                            ▼
                    ┌───────────────┐
                    │   Reports     │
                    │               │
                    │ • report.md   │
                    │ • insights.json│
                    │ • creatives.json│
                    └───────────────┘
```

## Project Structure

```
kasparro-agentic-fb-analyst-pankaj-kumar/
├── src/
│   ├── agents/
│   │   ├── planner.py           # Decomposes queries into subtasks
│   │   ├── data_agent.py        # Loads and summarizes dataset
│   │   ├── insight_agent.py     # Generates hypotheses with reasoning
│   │   ├── evaluator.py         # Validates insights quantitatively
│   │   ├── creative_generator.py # Generates creative recommendations
│   │   └── llm.py               # LLM integration
│   ├── orchestrator/
│   │   ├── __init__.py
│   │   └── workflow.py          # Orchestrates agent workflow
│   ├── utils.py                 # Data loading utilities
│   ├── io_schemas.py            # Pydantic models for I/O
│   └── run.py                   # Main CLI entry point
├── prompts/                     # Structured prompt templates
│   ├── planner.md
│   ├── insight.md
│   ├── evaluator.md
│   └── creative.md
├── config/
│   └── config.yaml              # Configuration file
├── data/                        # Data files
│   ├── README.md
│   ├── sample_data.csv
│   └── synthetic_fb_ads_undergarments.csv
├── reports/                     # Generated outputs
│   ├── report.md                # Human-readable report
│   ├── plan.json                # Analysis plan
│   ├── insights.json            # All insights with evaluation
│   ├── creatives.json           # Creative recommendations
│   ├── overview.json            # Period comparison
│   ├── segments.json            # Segment analysis
│   └── data_summary.json        # Data summary for planner
├── logs/                        # JSONL traces
├── tests/                       # Unit tests
│   ├── test_evaluator.py
│   ├── test_utils.py
│   └── test_schema_validation.py
└── requirements.txt
```

## Example Queries

```bash
# Analyze ROAS drop
python src/run.py "Analyze ROAS drop in last 7 days"

# Investigate revenue decline
python src/run.py "Why did revenue decline?"

# Check CTR issues
python src/run.py "What's causing low CTR?"

# Budget optimization
python src/run.py "How should I reallocate budget?"

# Creative performance
python src/run.py "Which creatives are underperforming?"
```

## Outputs

### Reports Directory
After running analysis, check `reports/` directory:

- **`report.md`** - Main human-readable report with:
  - Executive summary (LLM narrative)
  - Analysis plan with subtask decomposition
  - Overview metrics (current vs baseline)
  - Top insights with reasoning (Think→Analyze→Conclude)
  - Problem drivers (underperforming segments)
  - Creative recommendations for low-CTR campaigns

- **`plan.json`** - Structured analysis plan with:
  - Problem classification
  - Hypotheses to test
  - Subtask decomposition
  - Reasoning structure

- **`insights.json`** - Full insights data with:
  - All insights (validated and flagged)
  - Evaluation scores
  - Confidence metrics
  - Validation feedback

- **`creatives.json`** - Creative recommendations:
  - Target campaigns/adsets
  - New creative messages (hook, body, CTA)
  - Expected CTR improvement
  - Rationale

- **`overview.json`** - Period comparison metrics
- **`segments.json`** - Segment-level analysis
- **`data_summary.json`** - Data summary for planner

### Logs Directory
JSONL traces are saved to `logs/trace_YYYYMMDD_HHMMSS.jsonl`:
- Agent call traces
- LLM interactions (requests/responses)
- Evaluation scores
- Validation notes

## Validation & Quality Assurance

### Insight Validation Process

The system implements a rigorous validation process to ensure insight quality:

1. **Quantitative Validation**: 
   - Cross-checks all numerical claims against source data
   - Verifies mathematical consistency (e.g., ROAS = revenue/spend)
   - Validates percentage calculations and deltas

2. **Evidence Verification**:
   - Ensures insights reference actual data segments
   - Confirms metric values match segment tables
   - Flags insights with missing or inconsistent evidence

3. **Confidence Scoring**:
   - Each insight receives a confidence score (0.0-1.0)
   - Based on data quality, evidence strength, and calculation accuracy
   - Insights below `confidence_min` threshold (default: 0.6) are flagged for retry

4. **Feedback Loop**:
   - Evaluator provides structured feedback (strengths, improvements)
   - Low-confidence insights include retry reasons
   - System warns if >50% insights need retry

### Example Validation Output

```json
{
  "title": "Campaign 'Summer Sale' ROAS declined 15%",
  "confidence": 0.92,
  "evaluation": {
    "final": 0.92,
    "data_quality": 0.95,
    "evidence_strength": 0.90,
    "calculation_accuracy": 0.95,
    "feedback": {
      "strengths": ["Clear metric comparison", "Accurate calculations"],
      "improvements": ["Could include revenue impact"]
    }
  }
}
```

## Example Outputs

### Example 1: ROAS Drop Analysis

**Command:**
```bash
python src/run.py "Analyze ROAS drop in last 7 days"
```

**Sample Output (report.md excerpt):**
```markdown
## Executive Summary

**Performance Change:** ROAS declined by 2.97% (5.29 vs 5.45)
**Revenue Impact:** $-40,430 vs baseline period

## Top Insights

### 1. Campaign 'Summer Sale' ROAS declined 15%
**Impact:** HIGH | **Score:** 0.92 | **Confidence:** 0.92

**Reasoning:**
- *Think:* Campaign shows significant ROAS decline
- *Analyze:* ROAS dropped from 6.2 to 5.3, revenue decreased by $25K
- *Conclude:* Reallocate budget to higher-performing campaigns

### 2. Creative type 'Video' underperforming
**Impact:** MEDIUM | **Score:** 0.85 | **Confidence:** 0.88

**Reasoning:**
- *Think:* Video creatives showing lower CTR
- *Analyze:* CTR 0.8% vs 1.2% for static images
- *Conclude:* Test new video creative concepts
```

**Sample Output (creatives.json excerpt):**
```json
{
  "target_campaign": "Summer Sale",
  "current_performance": {
    "ctr": 0.008,
    "roas": 5.3
  },
  "expected_improvement": {
    "ctr_target": 0.012,
    "rationale": "Based on winning creative patterns"
  },
  "creative": {
    "hook": "Limited Time: Up to 50% Off Premium Collection",
    "body": "Discover our best-selling styles. Free shipping on orders over $50.",
    "cta": "Shop Now"
  },
  "rationale": "High-performing campaigns use urgency and value proposition"
}
```

### Example 2: Validation Summary

After running analysis, check `reports/insights.json` for validation details:

```json
{
  "insights_evaluation": {
    "summary": {
      "total": 45,
      "validated": 45,
      "low_confidence": 0,
      "avg_confidence": 0.96
    },
    "validated": [...],
    "needs_retry": []
  }
}
```

### Example 3: Log Trace

Check `logs/trace_YYYYMMDD_HHMMSS.jsonl` for detailed execution traces:

```json
{"timestamp": "2025-01-15T10:30:00", "event_type": "session_start", "data": {"task": "Analyze ROAS drop", "rows": 4500}}
{"timestamp": "2025-01-15T10:30:01", "event_type": "planner_complete", "data": {"plan_source": "rule_based"}}
{"timestamp": "2025-01-15T10:30:05", "event_type": "evaluation_complete", "data": {"validated": 45, "avg_confidence": 0.96}}
```

## How It Works

### Agent Workflow

1. **Planner Agent**: 
   - Decomposes user query into subtasks
   - Classifies problem type
   - Generates testable hypotheses
   - Uses LLM (if enabled) or rule-based planning

2. **Data Agent**:
   - Loads CSV and generates data summary
   - Compares current vs baseline periods
   - Performs segment-level analysis

3. **Insight Agent**:
   - Transforms data evidence into insights
   - Adds reasoning structure (Think→Analyze→Conclude)
   - Prioritizes by impact (high/medium/low)

4. **Evaluator Agent**:
   - Quantitatively validates insights
   - Cross-checks numbers against evidence
   - Provides feedback (strengths, improvements)
   - Flags low-confidence insights for retry

5. **Creative Generator**:
   - Identifies low-CTR campaigns
   - Adapts winning creative patterns
   - Generates new creative messages with rationale

### Planner-Evaluator Loop

The system implements a feedback loop:
- Evaluator validates insights
- Low-confidence insights are flagged
- Planner receives feedback to improve future hypotheses
- Warnings displayed if >50% insights need retry

## Testing

Run unit tests:

```bash
# Run all tests
pytest tests/

# Run specific test file
pytest tests/test_evaluator.py
pytest tests/test_utils.py

# With verbose output
pytest tests/ -v
```

## Troubleshooting

### Common Issues

1. **"Missing config/config.yaml"**
   - Ensure you're running from project root directory

2. **"OPENAI_API_KEY not set"**
   - This is optional - system falls back to rule-based planning
   - To use LLM features, set environment variable or add to `.env`

3. **"No data found"**
   - Check `DATA_CSV` environment variable if using custom data
   - Or ensure `use_sample_data: true` in config for sample data

4. **Import errors**
   - Activate virtual environment: `.venv\Scripts\activate` (Windows) or `source .venv/bin/activate` (Mac/Linux)
   - Install dependencies: `pip install -r requirements.txt`

5. **Low confidence insights**
   - System flags insights with confidence < threshold
   - Check `confidence_min` in config.yaml
   - Review `reports/insights.json` for detailed feedback

## Features

**Agentic Reasoning Architecture**
- Planner decomposes queries into subtasks
- Clear Planner-Evaluator feedback loop

**Structured Prompts**
- Layered prompts with JSON schema
- Think → Analyze → Conclude reasoning structure

**Quantitative Validation**
- Cross-validates numbers against evidence
- Mathematical consistency checks
- Reflection/retry logic

**Low-CTR Focus**
- Identifies underperforming campaigns
- Data-driven creative recommendations
- Expected improvement metrics

**Observability**
- JSONL traces in `logs/` directory for all agent interactions
- Detailed evaluation feedback and confidence scoring

## Dependencies

See `requirements.txt` for full list. Key dependencies:
- `pandas` - Data manipulation
- `numpy` - Numerical operations
- `pydantic` - Data validation
- `pyyaml` - Config parsing
- `typer` - CLI interface
- `rich` - Terminal output formatting
- `openai` - LLM integration (optional)
- `pytest` - Testing

## Release

- **Tag**: `v1.0`
- **Repository**: `https://github.com/pankajkr1702/kasparro-agentic-fb-analyst-pankaj-kumar`
- **Commit Hash**: See latest commit with `git rev-parse HEAD`

## Self-Review

See [SELF_REVIEW.md](SELF_REVIEW.md) for detailed design choices, tradeoffs, and architecture decisions.

**Highlights**:
- Agent-based architecture with clear separation of concerns
- Hybrid LLM + rule-based planner for reliability
- Externalized prompts for easy iteration
- Quantitative validation with evaluator feedback loop
- Multiple output formats (Markdown + JSON)

## Submission Instructions

For complete submission requirements and git setup, see [SUBMISSION_GUIDE.md](SUBMISSION_GUIDE.md).

**Quick Submission Checklist**:
1. Ensure at least 3 git commits
2. Create v1.0 release tag: `git tag -a v1.0 -m "Release v1.0"`
3. Create PR titled "self-review" referencing design choices
4. Submit repository URL, commit hash, release tag, and command used


