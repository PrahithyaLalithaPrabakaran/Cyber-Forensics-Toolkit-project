import os
import hashlib
from datetime import datetime

def hash_file(file_path):
    sha256_hash = hashlib.sha256()
    with open(file_path, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()

def collect_file_evidence(target_folder):
    info = []
    info.append("==== FILE EVIDENCE ====")
    info.append(f"Collected On: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    info.append(f"Target Folder: {target_folder}\n")

    for root, dirs, files in os.walk(target_folder):
        for file in files:
            path = os.path.join(root, file)
            try:
                hash_value = hash_file(path)
                info.append(f"File: {path} | SHA256: {hash_value}")
            except:
                info.append(f"File: {path} | [Error reading file]")

    evidence_path = os.path.join("evidence", "file_hashes.txt")
    with open(evidence_path, "w") as f:
        f.write("\n".join(info))

    print("[+] File evidence collected successfully.")
    print(f"[+] Saved to: {evidence_path}")
