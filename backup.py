#!/usr/bin/env python3
"""
CloudShift Backup Script
Creates a timestamped tarball of critical directories.
"""

import os
import tarfile
from datetime import datetime

BACKUP_DIR = "/home/ubuntu/backups"
SOURCE_DIRS = ["/home/ubuntu"]
RETENTION_DAYS = 7

def create_backup():
    os.makedirs(BACKUP_DIR, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_name = f"cloudshift_backup_{timestamp}.tar.gz"
    backup_path = os.path.join(BACKUP_DIR, backup_name)

    print(f"[INFO] Creating backup: {backup_path}")

    with tarfile.open(backup_path, "w:gz") as tar:
        for source in SOURCE_DIRS:
            if os.path.exists(source):
                tar.add(source, arcname=os.path.basename(source))
                print(f"[OK] Added: {source}")
            else:
                print(f"[WARN] Skipping missing path: {source}")

    size_mb = os.path.getsize(backup_path) / (1024 * 1024)
    print(f"[DONE] Backup complete — {size_mb:.2f} MB")
    return backup_path

if __name__ == "__main__":
    create_backup()
