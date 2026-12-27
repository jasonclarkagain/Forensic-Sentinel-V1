# Forensic Sentinel V1

Two small Python scripts for local drive-recovery automation: `main.py` runs PhotoRec in non-interactive carve mode against a block device and posts status updates to a Discord webhook, and `sorter.py` organizes recovered files into folders by extension.

## What's inside

- `main.py` — launches `photorec /log /cmd` via subprocess with hardcoded paths (default drive `/dev/sdb`, output to a local RAID mount) and sends progress/failure messages to a hardcoded Discord webhook URL
- `sorter.py` — walks a recovery directory and moves each file into `sorted/<extension>/`

## Run

```bash
pip install requests
python3 main.py        # runs the PhotoRec carve (needs root + photorec installed)
python3 sorter.py      # sorts /media/root/RAID1/recovered by extension
```

## Status

Early draft / personal tooling — drive paths and the webhook URL are hardcoded to the author's machine, so it will not run anywhere else without edits.
