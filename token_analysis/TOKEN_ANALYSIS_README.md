# Token Usage Analysis for DroidAgent

This directory contains scripts to analyze token usage across all DroidAgent experiments.

## Scripts

### `calculate_token_average.py`
The main analysis script that:
- Scans all experiment results in the `../results/` directory
- Extracts token usage data from `exp_data.json` files
- Extracts actual request counts from log files
- Calculates average tokens per request

### `token_usage_summary.py`
A convenience script that runs the main analysis and provides a formatted summary.

## Usage

### Quick Summary
```bash
# Navigate to the token analysis directory
cd token_analysis

# Activate the virtual environment
source ../droidAgentGemini/venv310/bin/activate

# Run the summary script
python token_usage_summary.py
```

### Detailed Analysis
```bash
# Navigate to the token analysis directory
cd token_analysis

# Activate the virtual environment
source ../droidAgentGemini/venv310/bin/activate

# Run the detailed analysis
python calculate_token_average.py
```

## Results

Based on the current experiment data:

- **Total Experiments**: 4 experiments with token usage data
- **Total Requests**: 171 actual LLM requests
- **Total Tokens**: 141,354 tokens
- **Average Tokens per Request**: 826.63 tokens

### Breakdown by Experiment:
- **eastereggs**: 1,246.89 tokens/request (19 requests)
- **triviaLLM**: 832.32 tokens/request (116 requests) 
- **flashLLM**: 473.74 tokens/request (19 requests)
- **calcLLM**: 712.53 tokens/request (17 requests)

## How It Works

1. **Token Tracking**: The system tracks tokens through the `APIUsageManager` class in `droidAgentGemini/droidagent/model.py`
2. **Request Counting**: Each successful LLM request increments a global `request_count` variable
3. **Data Storage**: Token usage is stored in `exp_data.json` files in each experiment directory
4. **Log Analysis**: Request counts are extracted from `logs/agent_run.log` files using regex pattern matching

## File Structure

```
results/
├── experiment1/
│   ├── exp_data.json          # Token usage data
│   └── logs/
│       └── agent_run.log      # Request count logs
├── experiment2/
│   └── ...
└── ...
```

The analysis scripts automatically discover and process all experiment directories.
