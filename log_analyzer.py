#!/usr/bin/env python3

import sys
import platform
import os
import argparse
from collections import Counter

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
				elif status == "FAILED":
					failed_per_entity[entity] += 1
						
		return {
			"total": total_lines,
			"success": success_count,
			"failed": failed_count,
			"events": event_counter.most_common(),
			"success_per_entity": success_per_entity,
			"failed_per_entity": failed_per_entity
		}

	except Exception as e:
		print(f"Error reading log file: {e}", file=sys.stderr)
		sys.exit(1)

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
			report_lines.append(f" - User: {user:<12} | IP: {ip:<15} | Status: {status:<7} | Count: {count}")

	else:
		report_lines.append("No failed login attempts found.")

	report_lines.append("-------------------- Completely Failed Logins -------------------")
	
	failed_entities = results ["failed_per_entity"]
	success_entities = results ["success_per_entity"]

	completely_failed = [
		(user, ip, count)
		for (user, ip), count in failed_entities.items()
		if success_entities.get((user, ip), 0) == 0 and count >= 5]

	if completely_failed:
		for user, ip, count in completely_failed:
			report_lines.append(f" - User: {user:<12} | IP: {ip:<15} | Failed Attempts: {count}")
	else:
		report_lines.append("No completely failed login attempts found.")

	report_lines.append("=============================================================")

	report_text = "\n".join(report_lines)
	print(report_text)

if __name__ == "__main__":
	main()