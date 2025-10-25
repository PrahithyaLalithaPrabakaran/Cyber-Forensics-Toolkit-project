import socket
import psutil
import os
from datetime import datetime

def collect_network_info():
    info = []
    info.append("==== NETWORK INFORMATION ====")
    info.append(f"Collected On: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    # Host and IP
    hostname = socket.gethostname()
    ip_address = socket.gethostbyname(hostname)
    info.append(f"Hostname: {hostname}")
    info.append(f"IP Address: {ip_address}")

    # Network Interfaces
    info.append("\n==== NETWORK INTERFACES ====")
    addrs = psutil.net_if_addrs()
    for interface_name, interface_addresses in addrs.items():
        for address in interface_addresses:
            if str(address.family) == 'AddressFamily.AF_INET':
                info.append(f"Interface: {interface_name}, IP: {address.address}, Netmask: {address.netmask}")
            elif str(address.family) == 'AddressFamily.AF_PACKET':
                info.append(f"Interface: {interface_name}, MAC: {address.address}")

    # Active Connections
    info.append("\n==== ACTIVE CONNECTIONS ====")
    for conn in psutil.net_connections():
        laddr = f"{conn.laddr.ip}:{conn.laddr.port}" if conn.laddr else ""
        raddr = f"{conn.raddr.ip}:{conn.raddr.port}" if conn.raddr else ""
        info.append(f"Type: {conn.type}, Local: {laddr}, Remote: {raddr}, Status: {conn.status}")

    evidence_path = os.path.join("evidence", "network_info.txt")
    with open(evidence_path, "w") as f:
        f.write("\n".join(info))

    print("[+] Network information collected successfully.")
    print(f"[+] Saved to: {evidence_path}")
