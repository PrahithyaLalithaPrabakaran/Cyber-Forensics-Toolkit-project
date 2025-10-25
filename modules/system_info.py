import platform
import psutil
import datetime
import os

def collect_system_info():
    info = []
    info.append("==== SYSTEM INFORMATION ====")
    info.append(f"System: {platform.system()}")
    info.append(f"Node Name: {platform.node()}")
    info.append(f"Release: {platform.release()}")
    info.append(f"Version: {platform.version()}")
    info.append(f"Machine: {platform.machine()}")
    info.append(f"Processor: {platform.processor()}")
    info.append(f"Boot Time: {datetime.datetime.fromtimestamp(psutil.boot_time())}")

    # CPU and Memory Info
    info.append("\n==== CPU AND MEMORY ====")
    info.append(f"CPU Cores: {psutil.cpu_count(logical=False)}")
    info.append(f"Logical Processors: {psutil.cpu_count(logical=True)}")
    info.append(f"Total RAM: {round(psutil.virtual_memory().total / (1024 ** 3), 2)} GB")

    # Save the evidence
    evidence_path = os.path.join("evidence", "system_info.txt")
    with open(evidence_path, "w") as f:
        f.write("\n".join(info))
    
    print("[+] System information collected successfully.")
    print(f"[+] Saved to: {evidence_path}")
