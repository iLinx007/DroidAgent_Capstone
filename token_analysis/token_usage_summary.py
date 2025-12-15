#!/usr/bin/env python3
"""
Quick summary script for token usage analysis.
This script provides a concise summary of token usage across all experiments.
"""

import subprocess
import sys
from pathlib import Path

def main():
    """Run the token calculation and provide a summary."""
    script_path = Path(__file__).parent / "calculate_token_average.py"
    
    print("="*80)
    print("DROIDAGENT LLM TOKEN USAGE ANALYSIS")
    print("="*80)
    print()
    
    try:
        # Run the calculation script
        result = subprocess.run([sys.executable, str(script_path)], 
                              capture_output=True, text=True, cwd=Path(__file__).parent)
        
        if result.returncode == 0:
            print(result.stdout)
        else:
            print("Error running calculation script:")
            print(result.stderr)
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
