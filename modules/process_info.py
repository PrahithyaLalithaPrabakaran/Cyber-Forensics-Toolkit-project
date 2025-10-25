import psutil
import os
from datetime import datetime

def collect_process_info():
    info = []
    info.append("==== RUNNING PROCESSES ====")
    info.append(f"Collected On: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    for proc in psutil.process_iter(['pid', 'name', 'username', 'cpu_percent', 'memory_percent']):
        try:
            pinfo = proc.info
            info.append(f"PID: {pinfo['pid']}, Name: {pinfo['name']}, "
                        f"User: {pinfo['username']}, CPU: {pinfo['cpu_percent']}%, "
                        f"Memory: {round(pinfo['memory_percent'], 2)}%")
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass

    evidence_path = os.path.join("evidence", "process_info.txt")
    with open(evidence_path, "w") as f:
        f.write("\n".join(info))
    
    print("[+] Process information collected successfully.")
    print(f"[+] Saved to: {evidence_path}")
