#!/usr/bin/env python3

import sys
import os
from collections import Counter


def analyze_log(file_path):
	if not os.path.isfile(file_path):
		print(f"Error: Log file '{file_path}' does not exist.", file=sys.stderr)
		sys.exit(1)

	total_lines = 0
	success_count = 0
	failed_count = 0
	event_counter = Counter()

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
				
				
		return {
			"total": total_lines,
			"success": success_count,
			"failed": failed_count,
			"events": event_counter.most_common()
		}

	except Exception as e:
		print(f"Error reading log file: {e}", file=sys.stderr)
		sys.exit(1)

def main():
	log_files = "sample_auth.log"
	results = analyze_log(log_files)

	report_lines = [
		"=================== Log Analysis Report ===================",
		f"Analyzed Log File: {log_files}",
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

	report_lines.append("=============================================================")

	report_text = "\n".join(report_lines)
	print(report_text)

if __name__ == "__main__":
	main()