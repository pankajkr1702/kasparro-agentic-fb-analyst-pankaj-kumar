# Submission Guide

This guide helps you complete the GitHub submission requirements.

## Repository Name
✅ Already correct: `kasparro-agentic-fb-analyst-pankaj-kumar`

## Required Structure
✅ All required directories and files are in place:
- ✅ `README.md` - Complete with setup, data path, commands, architecture diagram
- ✅ `requirements.txt` - Pinned versions
- ✅ `config/config.yaml` - Thresholds, paths, seeds
- ✅ `src/` - All code with `/agents`, `/orchestrator`, `/utils`
- ✅ `prompts/` - Prompt files (.md)
- ✅ `data/` - Sample dataset + `data/README.md`
- ✅ `logs/` - JSON logs directory
- ✅ `reports/` - report.md, insights.json, creatives.json
- ✅ `tests/` - Evaluator tests
- ✅ `Makefile` - setup, run, test, lint commands

## Git Hygiene Requirements

### 1. Initialize Git Repository (if not already done)
```bash
git init
```

### 2. Create At Least 3 Commits

Create meaningful commits that show the development history:

```bash
# First commit: Initial project structure
git add README.md requirements.txt config/ src/ prompts/ data/ tests/ Makefile
git commit -m "Initial commit: Project structure and core agents"

# Second commit: Add orchestrator and workflow
git add src/orchestrator/
git commit -m "Add orchestrator module for workflow coordination"

# Third commit: Documentation and examples
git add README.md SELF_REVIEW.md SUBMISSION_GUIDE.md
git commit -m "Add comprehensive documentation, architecture diagram, and submission guide"
```

### 3. Create v1.0 Release Tag

```bash
# Create and push the tag
git tag -a v1.0 -m "Release v1.0: Complete agentic FB analyst system"
git push origin v1.0  # If remote exists
```

### 4. Create Pull Request Titled 'self-review'

**Option A: If using GitHub:**
1. Push your repository to GitHub
2. Create a new branch: `git checkout -b self-review`
3. Push the branch: `git push origin self-review`
4. Create a Pull Request on GitHub with title: "self-review"
5. In the PR description, reference the design choices from `SELF_REVIEW.md`

**Option B: If repository is already on GitHub:**
```bash
git checkout -b self-review
git push origin self-review
# Then create PR via GitHub web interface
```

## Submission Checklist

Before submitting, ensure:

- [x] Repository name follows convention: `kasparro-agentic-fb-analyst-<firstname-lastname>`
- [x] All required directories exist (src/agents, src/orchestrator, src/utils, prompts/, data/, logs/, reports/, tests/)
- [x] README.md contains:
  - [x] Quick start instructions
  - [x] Data setup instructions
  - [x] Exact CLI command
  - [x] Architecture diagram
  - [x] Validation description
  - [x] Example outputs
- [x] requirements.txt has pinned versions
- [x] config/config.yaml has thresholds, paths, seeds
- [x] Sample dataset in data/ directory
- [x] data/README.md exists
- [x] reports/ contains: report.md, insights.json, creatives.json
- [x] Makefile has setup, run, test, lint commands
- [ ] At least 3 git commits (see instructions above)
- [ ] v1.0 release tag created (see instructions above)
- [ ] PR titled 'self-review' created (see instructions above)

## How to Submit

1. **Push to GitHub** (if not already):
   ```bash
   git remote add origin <your-github-repo-url>
   git push -u origin main
   ```

2. **Create Release Tag**:
   ```bash
   git tag -a v1.0 -m "Release v1.0"
   git push origin v1.0
   ```

3. **Create Self-Review PR**:
   - Create branch: `git checkout -b self-review`
   - Push: `git push origin self-review`
   - Create PR on GitHub with title "self-review"

4. **Submit the following information**:
   - **Repository URL**: `https://github.com/<username>/kasparro-agentic-fb-analyst-pankaj-kumar`
   - **Commit Hash**: `git rev-parse HEAD` (run this to get current commit)
   - **Release Tag**: `v1.0`
   - **Command Used**: `python src/run.py "Analyze ROAS drop in last 7 days"`

## Evidence Files

Ensure these files are committed to the repository:
- ✅ `reports/insights.json`
- ✅ `reports/creatives.json`
- ✅ `reports/report.md`
- ✅ `logs/` directory (at least one trace file as example)

## Reproducibility

The system is designed for reproducibility:
- ✅ Random seed set in `config/config.yaml` (random_seed: 42)
- ✅ Pinned versions in `requirements.txt`
- ✅ Sample dataset included in `data/`
- ✅ Config flag `use_sample_data` for full/sample switch

## Observability

Evidence of system execution:
- ✅ JSONL logs in `logs/` directory
- ✅ Structured JSON outputs in `reports/`
- ✅ Trace files with timestamps

