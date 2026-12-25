import argparse
import json
import random
import sys
from datetime import datetime, timedelta

def read_json_file(filename):
    # Reads user input from JSON-file with error handling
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

    log_lines = []
    base_time = datetime.now() - timedelta(minutes=30)

    for entry in users:
        ip = entry["ip"]
        username = entry["username"]

        if "attacker" in username.lower():
            attempts = random.randint(5, 10)
        else:
            attempts = random.randint(1, 4)

        for _ in range(attempts):
            base_time += timedelta(seconds=random.randint(2, 10))
            timestamp = base_time.strftime("%Y-%m-%d %H:%M:%S")
            line = f"{timestamp} [LOGIN_FAILED] User: {username} | IP: {ip}"
            log_lines.append(line)

    with open(output_file, "w", encoding="utf-8") as f:
        f.write("\n".join(log_lines) + "\n")

    print(f"Generated {len(log_lines)} log lines in '{output_file}'!")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Generate sample authentication logs."
    )
    parser.add_argument(
        "--output",
        default="sample_auth.log",
        help="Choose output filename (default: sample_auth.log)"
    )
    args = parser.parse_args()
    create_sample_log(args.output)
