import os, shutil
from pathlib import Path

def sort_recovered(source_dir):
    source = Path(source_dir)
    for file in source.rglob('*'):
        if file.is_file():
            ext = file.suffix.lower() or ".unknown"
            dest_dir = source / "sorted" / ext.strip('.')
            dest_dir.mkdir(parents=True, exist_ok=True)
            shutil.move(str(file), str(dest_dir / file.name))

if __name__ == "__main__":
    sort_recovered("/media/root/RAID1/recovered")
