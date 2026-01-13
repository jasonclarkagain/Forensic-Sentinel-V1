import subprocess, os, json, requests
from pathlib import Path

WEBHOOK_URL = "https://discord.com/api/webhooks/1460465226708422783/QR-8HK65lnGKmFqO38WP7syTd0enKP_BqM12D5qEW_uTXgyCHNqFx9jZl-ifVsvs_GnC"

def send_status(msg):
    requests.post(WEBHOOK_URL, json={"content": f"🕵️ **FORENSIC-SENTINEL**: {msg}"})

def run_recovery(drive="/dev/sdb", out="/media/root/RAID1/recovered"):
    Path(out).mkdir(parents=True, exist_ok=True)
    send_status(f"Starting deep-carve on {drive}. Results will save to RAID1.")
    
    # Photorec in non-interactive mode
    # /cmd: command line mode, /log: save log
    cmd = f"photorec /log /cmd {drive} partition_none,options,paranoid,keep_corrupted,search,destination,{out}"
    
    try:
        process = subprocess.Popen(cmd.split(), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        send_status("Sector analysis in progress... this may take time.")
        return True
    except Exception as e:
        send_status(f"CRITICAL FAILURE: {str(e)}")
        return False

if __name__ == "__main__":
    # Test recovery on the RAID1 partition itself for deleted items
    run_recovery("/media/root/RAID1")
