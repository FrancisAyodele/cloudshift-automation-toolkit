
#!/usr/bin/env python3
"""
CloudShift Monitor Script
Checks disk usage and critical services. Restarts services if they are down.
"""

import shutil
import subprocess
from datetime import datetime

LOG_FILE = "/home/ubuntu/automation/monitor.log"
DISK_THRESHOLD = 80  # percent
SERVICES = ["nginx", "cron"]   # services we want to watch

def log(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] {message}"
    print(line)
    with open(LOG_FILE, "a") as f:
        f.write(line + "\n")

def check_disk():
    total, used, free = shutil.disk_usage("/")
    percent = (used / total) * 100
    log(f"Disk usage: {percent:.1f}%")
    if percent > DISK_THRESHOLD:
        log(f"WARNING: Disk usage above {DISK_THRESHOLD}%!")
    return percent

def check_service(name):
    result = subprocess.run(
        f"systemctl is-active {name}",
        shell=True,
        capture_output=True,
        text=True
    )
    status = result.stdout.strip()
    if status == "active":
        log(f"Service {name}: OK")
    else:
        log(f"Service {name}: DOWN — attempting restart...")
        subprocess.run(f"sudo systemctl restart {name}", shell=True)
    return status

def main():
    log("=== Monitor started ===")
    check_disk()
    for svc in SERVICES:
        check_service(svc)
    log("=== Monitor finished ===")

if __name__ == "__main__":
    main()
