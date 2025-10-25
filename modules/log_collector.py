import os
from datetime import datetime

def collect_logs(log_folder):
    info = []
    info.append("==== LOG COLLECTION ====")
    info.append(f"Collected On: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    info.append(f"Log Folder: {log_folder}\n")

    for root, dirs, files in os.walk(log_folder):
        for file in files:
            if file.endswith(".log") or file.endswith(".txt"):
                path = os.path.join(root, file)
                info.append(f"Collected Log File: {path}")

    evidence_path = os.path.join("evidence", "logs_collected.txt")
    with open(evidence_path, "w") as f:
        f.write("\n".join(info))

    print("[+] Logs collected successfully.")
    print(f"[+] Saved to: {evidence_path}")
