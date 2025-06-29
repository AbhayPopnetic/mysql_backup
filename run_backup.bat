@echo off
cd /d "%~dp0"
if not exist "logs" mkdir "logs"
"C:\Users\ABHAY\anaconda3\python.exe" "backup.py" >> "logs\mysql_backup_log.txt" 2>&1