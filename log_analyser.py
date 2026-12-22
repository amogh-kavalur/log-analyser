import sys
from pathlib import Path

def analyse_log_file(file_path):

    log_details = {
        "INFO": [],
        "WARNING": [],
        "ERROR": [],
        "DEBUG": []
    }

    total_entries = 0

    try:
        with open(file_path, "r", encoding="utf-8") as log_file:
            for line_number, line in enumerate(log_file, start=1):
                line = line.strip()
                
                if not line:
                    continue
                total_entries += 1
                parts = line.split()
                
                if len(parts) >= 3:
                    log_level = parts[2]

                    if log_level in log_details:
                        log_details[log_level].append(line_number)

    except FileNotFoundError:
        print(f"Error: File not found: {file_path}")
        return

    except PermissionError:
        print(f"Error: Permission denied: {file_path}")
        return

    print("\nLog Analysis Summary")
    print("--------------------")

    for log_level, line_numbers in log_details.items():

        print(f"\n{log_level}: {len(line_numbers)} entries")
        print(f"Line numbers: {line_numbers}")

    print(f"\nTotal log entries: {total_entries}")

if __name__ == "__main__":

    if len(sys.argv) < 2:
        print("Usage: python log_analyser.py <log_file_path>")
        sys.exit(1)

    log_file_path = Path(sys.argv[1])

    analyse_log_file(log_file_path)
