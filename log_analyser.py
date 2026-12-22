import sys
from pathlib import Path

def analyse_log_file(file_path):

    log_details = {"INFO": [], "WARNING": [], "ERROR": [], "DEBUG": []}
    total_entries = 0

    try:
        with open(file_path, "r", encoding="utf-8") as log_file:

            for line_number, line in enumerate(log_file, start=1):
                if not line.strip():
                    continue

                total_entries += 1
                # The log level is the third item in each sample log line.
                parts = line.split()

                if len(parts) >= 3 and parts[2] in log_details:
                    log_details[parts[2]].append(line_number)

    except (FileNotFoundError, PermissionError) as error:
        print(f"Error: {error}")
        return

    print("\nLog Analysis Summary")
    print("--------------------")

    for level, lines in log_details.items():
        print(f"{level}: {len(lines)} entries | Line numbers: {lines}")

    print(f"\nTotal log entries: {total_entries}")

# if __name__ == "__main__":
    # # Look for sample.log in the same folder as this Python file.
    # log_file_path = Path(__file__).with_name("sample.log")
    # analyse_log_file(log_file_path)

if __name__ == "__main__":
#Read arguments passed from terminal
    if len(sys.argv) < 2:
        print("Usage: python log_analyser.py <log_file_path>")
        #Exit when required input is missing 
        sys.exit(1)


#Get the log file path
    analyse_log_file(Path(sys.argv[1]))
#Handle file paths & Read arguments passed from terminal 
# (uncomment line 52 & 53 and use it instead of line 49)
    # log_file_path = Path(sys.argv[1])
    # analyse_log_file(log_file_path)