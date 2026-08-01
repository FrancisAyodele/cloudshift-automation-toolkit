#!/usr/bin/env python3
"""
CloudShift Master Script
Runs backup → deploy → monitor in sequence.
"""

import subprocess
import sys
from datetime import datetime

SCRIPTS = ["backup.py", "deploy.py", "monitor.py"]

def run_script(name):
    print(f"\n{'='*50}")
    print(f" Running {name}")
    print(f"{'='*50}")
    result = subprocess.run([sys.executable, name])
    if result.returncode != 0:
        print(f"[FAILED] {name} exited with code {result.returncode}")
        return False
    print(f"[SUCCESS] {name} completed")
    return True

def main():
    start = datetime.now()
    print(f"CloudShift Automation Toolkit started at {start}")
    print("-" * 50)

    success = True
    for script in SCRIPTS:
        if not run_script(script):
            success = False
            break

    end = datetime.now()
    duration = (end - start).total_seconds()
    print("\n" + "=" * 50)
    if success:
        print(f"All tasks completed successfully in {duration:.1f} seconds")
    else:
        print(f"Toolkit finished with errors after {duration:.1f} seconds")
    print("=" * 50)

if __name__ == "__main__":
    main()
