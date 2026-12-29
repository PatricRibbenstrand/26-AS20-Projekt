#!/usr/bin/env python3

import sys
import platform
import os
import argparse
from collections import Counter

# Minimum number of failed attempts without any success to flag an entity.
FAILED_ATTEMPT_THRESHOLD = 5
UNKNOWN_VALUE = "UNKNOWN"

def check_environment():
	if sys.version_info < (3, 6):
		print("Error: Python 3.6 or higher is required.", file=sys.stderr)
		sys.exit(1)
	
	if platform.system() not in ["Linux", "Darwin", "Windows"]:
		print(f"Error: Unsupported operating system '{platform.system()}'.")
		sys.exit(1)
    
def parse_arguments():
	parser = argparse.ArgumentParser(description="Analyze authentication logs for failed login attempts.")
	parser.add_argument("-f", "--file", default="sample_auth.log", help="Path to the log file (default: sample_auth.log)")

	return parser.parse_args()

def analyze_log(file_path):
	if not os.path.isfile(file_path):
		print(f"Error: Log file '{file_path}' does not exist.", file=sys.stderr)
		sys.exit(1)

	total_lines = 0
	success_count = 0
	failed_count = 0
	event_counter = Counter()
	success_per_entity = Counter()
	failed_per_entity = Counter()
	success_per_user = Counter()
	failed_per_user = Counter()
	success_per_ip = Counter()
	failed_per_ip = Counter()

	try:
		with open(file_path, "r", encoding="utf-8") as f:
			for line in f:
				line = line.strip()
				if not line:
					continue

				total_lines += 1

				status = None
				if "[LOGIN_SUCCESS]" in line:
					status = "SUCCESS"
					success_count += 1

				elif "[LOGIN_FAILED]" in line:
					status = "FAILED"
					failed_count += 1

				parts = line.split()
				username = "UNKNOWN"
				ip_address = "UNKNOWN"

				for i, part in enumerate(parts):
					if part.lower() in ["user:", "user"] and i + 1 < len(parts):
						username = parts[i + 1].strip("'\"")

					if part.count(".") == 3 and part.replace(".", "").isdigit():
						ip_address = part
				
				event_counter[(username, ip_address, status)] += 1
				entity = (username, ip_address)
				if status == "SUCCESS":
					success_per_entity[entity] += 1
					success_per_user[username] += 1
					success_per_ip[ip_address] += 1
				elif status == "FAILED":
					failed_per_entity[entity] += 1
					failed_per_user[username] += 1
					failed_per_ip[ip_address] += 1
						
		return {
			"total": total_lines,
			"success": success_count,
			"failed": failed_count,
			"events": event_counter.most_common(),
			"success_per_entity": success_per_entity,
			"failed_per_entity": failed_per_entity,
			"success_per_user": success_per_user,
			"failed_per_user": failed_per_user,
			"success_per_ip": success_per_ip,
			"failed_per_ip": failed_per_ip
		}

	except Exception as e:
		print(f"Error reading log file: {e}", file=sys.stderr)
		sys.exit(1)

def find_suspicious_entities(failed_counter, success_counter, ignore_unknown=False):
	# Flag entities with at least FAILED_ATTEMPT_THRESHOLD failures and zero successes.
	return [
		(entity, count)
		for entity, count in failed_counter.items()
		if (not ignore_unknown or entity != UNKNOWN_VALUE)
		and success_counter.get(entity, 0) == 0
		and count >= FAILED_ATTEMPT_THRESHOLD
	]

def main():
	check_environment()
	args = parse_arguments()
	results = analyze_log(args.file)


	report_lines = [
		"=================== Log Analysis Report ===================",
		f"Analyzed Log File: {args.file}",
		f"Total Log Lines: {results['total']}",
		f"Successful Logins: {results['success']}",
		f"Failed Logins: {results['failed']}",
		"-------------------- Detailed Login Activity -------------------",
	]

	if results['events']:
		for (user, ip, status), count in results['events']:
			# Unknown status occurs when a line does not match the expected log format.
			status_label = status if status is not None else UNKNOWN_VALUE
			report_lines.append(f" - User: {user:<12} | IP: {ip:<15} | Status: {status_label:<7} | Count: {count}")

	else:
		report_lines.append("No failed login attempts found.")

	report_lines.append("-------------------- Completely Failed Logins -------------------")
	
	failed_entities = results ["failed_per_entity"]
	success_entities = results ["success_per_entity"]

	completely_failed = [
		(user, ip, count)
		for (user, ip), count in find_suspicious_entities(failed_entities, success_entities)
	]

	if completely_failed:
		for user, ip, count in completely_failed:
			report_lines.append(f" - User: {user:<12} | IP: {ip:<15} | Failed Attempts: {count}")
	else:
		report_lines.append("No completely failed login attempts found.")

	report_lines.append("-------------------- Suspicious Accounts -------------------")
	suspicious_users = find_suspicious_entities(
		results["failed_per_user"], results["success_per_user"], ignore_unknown=True
	)
	if suspicious_users:
		for user, count in suspicious_users:
			report_lines.append(f" - User: {user:<12} | Failed Attempts: {count}")
	else:
		report_lines.append("No suspicious accounts found.")

	report_lines.append("-------------------- Suspicious IP Addresses -------------------")
	suspicious_ips = find_suspicious_entities(
		results["failed_per_ip"], results["success_per_ip"], ignore_unknown=True
	)
	if suspicious_ips:
		for ip_address, count in suspicious_ips:
			report_lines.append(f" - IP: {ip_address:<15} | Failed Attempts: {count}")
	else:
		report_lines.append("No suspicious IP addresses found.")

	report_lines.append("=============================================================")

	report_text = "\n".join(report_lines)
	print(report_text)

if __name__ == "__main__":
	main()