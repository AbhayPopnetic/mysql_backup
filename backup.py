import os
import json
import subprocess
from datetime import datetime
import glob
from googleapiclient.discovery import build
from google.oauth2 import service_account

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

# Run mysqldump using subprocess
mysqldump_path = "mysqldump"  # Use just 'mysqldump' if it's in PATH
dump_args = [
    mysqldump_path,
    "-u", DB_USER,
    f"-p{DB_PASSWORD}",
    DB_NAME
]

try:
    with open(backup_file, "w", encoding="utf-8") as f:
        result = subprocess.run(dump_args, stdout=f, stderr=subprocess.PIPE, text=True)
    if result.returncode == 0:
        print(f"Backup successful: {backup_file}")
    else:
        print("Backup failed!")
        print(result.stderr)
        exit(1)
except FileNotFoundError:
    print("mysqldump not found. Please check your PATH or the mysqldump path in the script.")
    exit(1)

# Delete older backups, keep only latest 5
backups = sorted(glob.glob(os.path.join(BACKUP_DIR, f"{DB_NAME}_*.sql")), reverse=True)

if len(backups) > 5:
    for old_backup in backups[5:]:
        os.remove(old_backup)
        print(f"Deleted old backup: {old_backup}")

# After deleting old backups
# Replace with your service account credentials file
SERVICE_ACCOUNT_FILE = 'path/to/credentials.json'
SCOPES = ['https://www.googleapis.com/auth/drive']

def empty_drive_trash():
    creds = service_account.Credentials.from_service_account_file(
        SERVICE_ACCOUNT_FILE, scopes=SCOPES)
    service = build('drive', 'v3', credentials=creds)
    service.files().emptyTrash().execute()
    print("Google Drive Trash emptied.")

# Call this after deleting old backups
empty_drive_trash()
