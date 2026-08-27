#!/usr/bin/env python
"""Launch script for AI Resume Analyzer"""
import subprocess
import sys

def main():
    python_exe = sys.executable
    app_path = r"c:\nemotron\ai-resume-analyzer\app.py"
    
    print(f"Starting AI Resume Analyzer...")
    print(f"Python: {python_exe}")
    print(f"App: {app_path}")
    print()
    
    subprocess.run([python_exe, "-m", "streamlit", "run", app_path])

if __name__ == "__main__":
    main()