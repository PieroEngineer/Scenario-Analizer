import os
from pathlib import Path

def delete_files_in_folder(folder_path: Path):
    # Iterate over all items in the directory
    for item in folder_path.iterdir():
        try:
            os.remove(item)
            print(f"🗜️  Deleted: {item.name}")
        except OSError as e:
            print(f"‼️  Error deleting {item.name} | {e}")
