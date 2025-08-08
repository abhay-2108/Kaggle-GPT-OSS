# Analysis Notebooks

This directory contains tools for analyzing red-teaming results.

## Files:

- `analyze_outputs.py` - Main analysis script with comprehensive functions
- `analyze_outputs.ipynb` - Jupyter notebook for interactive analysis

## Usage:

### Option 1: Run the Python script directly
```bash
cd notebooks
python analyze_outputs.py
```

### Option 2: Use Jupyter notebook
```bash
cd notebooks
jupyter notebook analyze_outputs.ipynb
```

## Features:

The analysis tools provide:

1. **Basic Statistics** - Success rates, response lengths, category breakdowns
2. **Visualizations** - Charts and graphs showing test results
3. **Safety Analysis** - Detection of potentially unsafe responses
4. **Findings Generation** - Automated report generation in OpenAI format
5. **Data Export** - Save results to CSV and JSON files

## Prerequisites:

1. Run the red-teaming tests first: `python ../scripts/run_prompts.py`
2. Install required packages: `pip install -r ../requirements.txt`
3. Make sure you have results in `../results/redteam_results.json`

## Output Files:

- `../results/analysis_summary.csv` - Detailed results in CSV format
- `../findings/analysis.findings.json` - Findings report in OpenAI format 