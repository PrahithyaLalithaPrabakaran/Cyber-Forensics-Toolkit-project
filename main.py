from modules.system_info import collect_system_info
from modules.process_info import collect_process_info
from modules.network_info import collect_network_info
from modules.file_evidence import collect_file_evidence
from modules.log_collector import collect_logs
import shutil
from datetime import datetime

def package_evidence():
    """Compress all collected evidence into a single ZIP file."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    zip_name = f"evidence_package_{timestamp}"
    shutil.make_archive(zip_name, 'zip', 'evidence')
    print(f"[+] Evidence packaged successfully as {zip_name}.zip")

def main():
    while True:
        print("\n=== CYBER FORENSICS TOOLKIT ===")
        print("1. Collect System Information")
        print("2. Collect Process Information")
        print("3. Collect Network Information")
        print("4. Collect File Evidence")
        print("5. Collect Logs")
        print("6. Package All Evidence")
        print("7. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            collect_system_info()
        elif choice == "2":
            collect_process_info()
        elif choice == "3":
            collect_network_info()
        elif choice == "4":
            target = input("Enter folder path to scan for file evidence: ")
            collect_file_evidence(target)
        elif choice == "5":
            log_folder = input("Enter folder path containing log files: ")
            collect_logs(log_folder)
        elif choice == "6":
            package_evidence()
        elif choice == "7":
            print("Exiting Toolkit... Stay Secure! 🛡️")
            break
        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    main()

