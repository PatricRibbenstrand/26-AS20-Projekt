import argparse
import json
import random
import sys
from datetime import datetime, timedelta

def read_json_file(filename):
    #Reads user input from JSON-file with errorhandling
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

    #Makes a empty list to store the log lines and sets the base timestamp to 30 min ago.
    log_lines = []
    base_time = datetime.now() - timedelta(minutes=30)

    #Iterate through each user.
    for entry in users:
        #Extract IP and username from each entry in the test_user.json file. 
        ip = entry["ip"]
        username = entry["username"]

        
        #Determines the number of attempts based on the username. If the username contains "attacker", it generates a random number of attempts between 6 and 10. Otherwise, it generates a random number of attempts between 1 and 5.
        # Under 5 attempts are OK, more then 5 are WARNING.
        if username.lower() in target_accounts:

        #Generates failed attempt log lines with timestamps incremented by a range of 2 to 10 seconds.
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
    #Saves all generated log lines to sample:auth.log.
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("\n".join(log_lines) + "\n")

    print(f"Generated {len(log_lines)} log lines in '{output_file}'!")

#Runs the script when executed.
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
