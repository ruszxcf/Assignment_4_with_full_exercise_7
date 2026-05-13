import os

from log_analyzer.decorators import log_call, timer
from log_analyzer.filters import ErrorIterator
from log_analyzer.parser import parse_line
from log_analyzer.reader import read_logs

print("Task 7")

def create_sample_log():
    sample_data = """2024-01-15 09:32:11 ERROR 192.168.1.1 - Disk quota exceeded
2024-01-15 09:33:05 INFO  10.0.0.5 - User login successful
2024-01-15 09:40:01 WARNING 10.0.0.9 - High CPU usage
2024-01-15 09:42:18 ERROR 192.168.1.1 - Connection timeout
2024-01-15 09:45:00 ERROR 172.16.0.4 - Database connection failed
2024-01-15 09:50:22 INFO  10.0.0.5 - User logout successful"""

    with open("sample.log", "w", encoding="utf-8") as f:
        f.write(sample_data.strip())

@log_call
@timer
def analyze(filepath):
    print("--- Starting Analysis ---")

    all_lines = []
    for line in read_logs(filepath):
        all_lines.append(line)

    total_lines = len(all_lines)

    error_lines = []
    error_iterator = ErrorIterator(all_lines)
    for err_line in error_iterator:
        error_lines.append(err_line)

    parsed_errors_count = 0
    unique_ips = []

    for err_line in error_lines:
        parsed_data = parse_line(err_line)
        if parsed_data:
            parsed_errors_count = parsed_errors_count + 1
            ip = parsed_data["ip"]
            if ip not in unique_ips:
                unique_ips.append(ip)

    print("\n!!! SUMMARY REPORT !!!")
    print(f"Total lines read from log file: {total_lines}")
    print(f"Number of ERROR entries found:  {parsed_errors_count}")
    print(f"Unique IP addresses with errors: {len(unique_ips)} {unique_ips}")
    print("\n")

create_sample_log()
analyze("sample.log")
print("-----------------------------------------------")