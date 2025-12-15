#!/usr/bin/env python3
"""
Script to calculate the average number of tokens used per request to the LLM
across all experiment results.
"""

import json
import os
import glob
import re
from pathlib import Path

def load_experiment_data(file_path):
    """Load experiment data from a JSON file."""
    try:
        with open(file_path, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError) as e:
        print(f"Error loading {file_path}: {e}")
        return None

def extract_token_usage(data):
    """Extract token usage information from experiment data."""
    if not data or 'API_usage' not in data:
        return None
    
    api_usage = data['API_usage']
    if not api_usage:
        return None
    
    # Look for custom-llm usage
    if 'custom-llm' in api_usage:
        usage = api_usage['custom-llm']
        return {
            'prompt_tokens': usage.get('prompt_tokens', 0),
            'completion_tokens': usage.get('completion_tokens', 0),
            'total_tokens': usage.get('total_tokens', 0)
        }
    
    return None

def extract_request_count_from_logs(experiment_dir):
    """Extract the actual request count from log files."""
    log_file = experiment_dir / "logs" / "agent_run.log"
    if not log_file.exists():
        return None
    
    try:
        with open(log_file, 'r') as f:
            content = f.read()
        
        # Find all request count messages
        pattern = r'The total number of requests sent to custom LLM: (\d+)'
        matches = re.findall(pattern, content)
        
        if matches:
            # Return the highest request count (final count)
            return max(int(match) for match in matches)
        return None
    except Exception as e:
        print(f"Error reading log file {log_file}: {e}")
        return None

def calculate_average_tokens():
    """Calculate average tokens per request across all experiments."""
    
    # Find all experiment data files in droidAgentGemini/evaluation/data_new
    results_dir = Path(__file__).parent.parent / "droidAgentGemini" / "evaluation" / "data_new"
    exp_data_files = list(results_dir.glob("**/exp_data.json"))
    
    print(f"Found {len(exp_data_files)} experiment data files")
    
    total_experiments = 0
    total_prompt_tokens = 0
    total_completion_tokens = 0
    total_tokens = 0
    total_requests = 0
    
    experiments_with_usage = []
    
    for file_path in exp_data_files:
        print(f"\nProcessing: {file_path}")
        
        data = load_experiment_data(file_path)
        if not data:
            continue
            
        usage = extract_token_usage(data)
        if not usage:
            print(f"  No token usage data found")
            continue
        
        # Get the experiment directory (parent of exp_data.json)
        experiment_dir = file_path.parent
        
        # Extract actual request count from logs
        actual_requests = extract_request_count_from_logs(experiment_dir)
        
        if actual_requests is None:
            print(f"  No request count found in logs, skipping")
            continue
        
        experiments_with_usage.append({
            'file': str(file_path),
            'prompt_tokens': usage['prompt_tokens'],
            'completion_tokens': usage['completion_tokens'],
            'total_tokens': usage['total_tokens'],
            'actual_requests': actual_requests
        })
        
        total_experiments += 1
        total_prompt_tokens += usage['prompt_tokens']
        total_completion_tokens += usage['completion_tokens']
        total_tokens += usage['total_tokens']
        total_requests += actual_requests
        
        print(f"  Prompt tokens: {usage['prompt_tokens']}")
        print(f"  Completion tokens: {usage['completion_tokens']}")
        print(f"  Total tokens: {usage['total_tokens']}")
        print(f"  Actual requests: {actual_requests}")
    
    if total_experiments == 0:
        print("No experiments with token usage data found!")
        return
    
    print(f"\n{'='*60}")
    print("SUMMARY")
    print(f"{'='*60}")
    print(f"Total experiments with usage data: {total_experiments}")
    print(f"Total prompt tokens: {total_prompt_tokens:,}")
    print(f"Total completion tokens: {total_completion_tokens:,}")
    print(f"Total tokens: {total_tokens:,}")
    print(f"Total actual requests: {total_requests:,}")
    
    if total_requests > 0:
        avg_tokens_per_request = total_tokens / total_requests
        avg_prompt_tokens_per_request = total_prompt_tokens / total_requests
        avg_completion_tokens_per_request = total_completion_tokens / total_requests
        
        print(f"\nAVERAGE TOKENS PER REQUEST:")
        print(f"Average total tokens per request: {avg_tokens_per_request:.2f}")
        print(f"Average prompt tokens per request: {avg_prompt_tokens_per_request:.2f}")
        print(f"Average completion tokens per request: {avg_completion_tokens_per_request:.2f}")
    
    print(f"\nDETAILED BREAKDOWN BY EXPERIMENT:")
    print(f"{'='*80}")
    for exp in experiments_with_usage:
        print(f"File: {exp['file']}")
        print(f"  Total tokens: {exp['total_tokens']:,}")
        print(f"  Actual requests: {exp['actual_requests']}")
        if exp['actual_requests'] > 0:
            avg_for_exp = exp['total_tokens'] / exp['actual_requests']
            print(f"  Avg tokens per request: {avg_for_exp:.2f}")
        print()

if __name__ == "__main__":
    calculate_average_tokens()
