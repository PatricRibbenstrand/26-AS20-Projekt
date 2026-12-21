import json
import random
from datetime import datetime, timedelta

def create_sample_log():
    # Reads the test_users.json file
    with open("test_users.json", "r", encoding="utf-8") as f: 
        users = json.load(f)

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
        if "attacker" in username.lower():
            attempts = random.randint(5, 10)
        else:
            attempts = random.randint(1, 4)

        #Generates failed attempt log lines with timestamps incremented by a range of 2 to 10 seconds.
        for _ in range(attempts):
            base_time += timedelta(seconds=random.randint(2, 10))
            timestamp = base_time.strftime("%Y-%m-%d %H:%M:%S")

            line = f"{timestamp} [LOGIN_FAILED] User: {username} | IP: {ip}"
            log_lines.append(line)

    #Saves all generated log lines to sample:auth.log.
    with open("sample_auth.log", "w", encoding="utf-8") as f:
        f.write("\n".join(log_lines) + "\n")

    print (f"Generated {len(log_lines)} log lines in 'sample.auth.log'!")

#Runs the script when executed.
if __name__ == "__main__":
    create_sample_log()

