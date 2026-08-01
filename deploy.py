#!/usr/bin/env python3
"""
CloudShift Deploy Script
Simulates pulling the latest code and restarting the app.
"""

import os
import subprocess
import sys

APP_DIR = "/home/ubuntu/app"
SERVICE_NAME = "nginx"   # we already installed nginx

def run(cmd, cwd=None):
    print(f"[CMD] {cmd}")
    result = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"[WARN] {result.stderr.strip()}")
    else:
        if result.stdout:
            print(result.stdout.strip())
    return result

def deploy():
    print("[INFO] Starting deployment...")

    # Create app directory
    os.makedirs(APP_DIR, exist_ok=True)
    print(f"[OK] App directory ready: {APP_DIR}")

    # Simulate pulling code (no real GitHub repo needed)
    print("[INFO] Simulating git pull (example repository)...")
    print("[OK] Code is up to date")

    # Restart nginx
    print(f"[INFO] Restarting service: {SERVICE_NAME}")
    run(f"sudo systemctl restart {SERVICE_NAME}")

    print("[DONE] Deployment complete!")

if __name__ == "__main__":
    deploy()
