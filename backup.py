import os
import json
import subprocess
from datetime import datetime
import glob

# Load config
with open('config.json') as f:
    config = json.load(f)

DB_NAME = config['db_name']
DB_USER = config['user']
DB_PASSWORD = config['password']
BACKUP_DIR = config['backup_dir']

# Ensure backup directory exists
os.makedirs(BACKUP_DIR, exist_ok=True)

# Generate filename with date-time
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
backup_file = os.path.join(BACKUP_DIR, f"{DB_NAME}_{timestamp}.sql")

# Run mysqldump
dump_command = f"mysqldump -u {DB_USER} -p{DB_PASSWORD} {DB_NAME} > {backup_file}"
exit_code = os.system(dump_command)

if exit_code == 0:
    print(f"Backup successful: {backup_file}")
else:
    print("Backup failed!")
    exit(1)

# Delete older backups, keep only latest 5
backups = sorted(glob.glob(os.path.join(BACKUP_DIR, f"{DB_NAME}_*.sql")), reverse=True)

if len(backups) > 5:
    for old_backup in backups[5:]:
        os.remove(old_backup)
        print(f"Deleted old backup: {old_backup}")
