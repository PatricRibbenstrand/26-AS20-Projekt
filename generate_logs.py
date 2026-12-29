import argparse
import json
import random
import sys
import platform
from datetime import datetime, timedelta

def check_environment():
	if sys.version_info < (3, 6):
		print("Error: Python 3.6 or higher is required.", file=sys.stderr)
		sys.exit(1)
	
	if platform.system() not in ["Linux", "Darwin", "Windows"]:
		print(f"Error: Unsupported operating system '{platform.system()}'.")
		sys.exit(1)

def read_json_file(filename):

    try:
        with open(filename, 'r', encoding='utf-8') as file:
            data = json.load(file)
            if not data:
                print(f"Error: {filename} is empty")
                sys.exit(1)
            return data

    except (FileNotFoundError, json.JSONDecodeError) as e:
        print(f"Error loading {filename}: {e}")
        sys.exit(1)

def create_sample_log(output_file="sample_auth.log"):
    users = read_json_file("test_users.json")
    target_accounts = ["admin", "administrator", "root", "guest"]

    log_lines = []
    base_time = datetime.now() - timedelta(minutes=30)

    for entry in users:
        
        ip = entry["ip"]
        username = entry["username"]

        if username.lower() in target_accounts:
            for _ in range(5):
                base_time += timedelta(seconds=random.randint(2, 10))
                timestamp = base_time.strftime("%Y-%m-%d %H:%M:%S")
                line = f"{timestamp} [LOGIN_FAILED] User: {username} | IP: {ip}"
                log_lines.append(line)
        
        else:
            succes_on_attempt = random.randint(1, 4)

            for attempt in range(1, succes_on_attempt + 1):
                base_time += timedelta(seconds=random.randint(2, 10))
                timestamp = base_time.strftime("%Y-%m-%d %H:%M:%S")
            
                if attempt == succes_on_attempt:
                    log_lines.append(f"{timestamp} [LOGIN_SUCCESS] User: {username} | IP: {ip}")
                    
                else:
                    log_lines.append(f"{timestamp} [LOGIN_FAILED] User: {username} | IP: {ip}")
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("\n".join(log_lines) + "\n")

    print(f"Generated {len(log_lines)} log lines in '{output_file}'!")

def main():
    check_environment()

    parser = argparse.ArgumentParser(
        description="Generate sample authentication logs."
    )
    parser.add_argument(
        "-o", "--output",
        default="sample_auth.log",
        help="Choose output filename (default: sample_auth.log)"
    )
    args = parser.parse_args()
    create_sample_log(args.output)

if __name__ == "__main__":
    main()