from pathlib import Path
from datetime import datetime
import shutil

# Personal details
student_id = "2025-0248"
student_name = "Eddie Boy Bernaldez"

# Folder paths
source_folder = Path.home() / "Documents" / "Activity_5_Files"
backup_folder = source_folder / f"backup_{student_id}"
log_file = backup_folder / f"backup_log_{student_id}.txt"

# Create backup folder if it doesn't exist
backup_folder.mkdir(parents=True, exist_ok=True)

def create_backup(filename: str):
    original = source_folder / filename

    # Check if the file exists
    if not original.exists():
        print(f"File not found: {filename}")
        return

    # Generate timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    # Build backup filename using student ID and timestamp
    backup_name = f"{original.stem}_{student_id}_{timestamp}{original.suffix}"
    backup_path = backup_folder / backup_name

    # Copy the file
    shutil.copy2(original, backup_path)

    # Get file size
    file_size = original.stat().st_size

    # Write to log
    with log_file.open("a", encoding="utf-8") as log:
        log.write(f"{'='*50}\n")
        log.write(f"Student ID   : {student_id}\n")
        log.write(f"Student Name : {student_name}\n")
        log.write(f"Original File: {filename}\n")
        log.write(f"Timestamp    : {timestamp}\n")
        log.write(f"File Size    : {file_size} bytes\n")
        log.write(f"Backup Path  : {backup_path}\n")
        log.write(f"{'='*50}\n\n")

    # Confirm to user
    print(f"Backup completed for {student_id} ({student_name})")
    print(f"File saved as: {backup_name}")
    print(f"Log updated at: {backup_folder}\n")

def list_all_backups():
    backups = list(backup_folder.glob("*.txt")) + list(backup_folder.glob("*.csv"))
    # exclude the log file itself
    backups = [b for b in backups if "backup_log" not in b.name]
    if backups:
        print(f"\nAll backups in {backup_folder}:")
        for b in backups:
            print(f"  - {b.name}")
    else:
        print("No backups found yet.")

# Run demonstration — back up these files
print("=== Smart Backup System ===\n")
create_backup(f"intro_{student_id}.txt")
create_backup(f"lines_{student_id}.txt")
create_backup(f"merged_{student_id}.txt")

# List all backups
list_all_backups()

# Show log contents
print(f"\n--- Backup Log ---")
if log_file.exists():
    print(log_file.read_text(encoding="utf-8"))