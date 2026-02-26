from datetime import datetime
from collections import Counter


def parse_log_file(file_path):
    logs = []
    malformed_count = 0

    with open(file_path, "r") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            parts = line.split(" | ")

            if len(parts) != 3:
                malformed_count += 1
                continue

            timestamp_str, level, message = parts

            try:
                timestamp = datetime.fromisoformat(
                    timestamp_str.replace("Z", "+00:00")
                )
            except ValueError:
                malformed_count += 1
                continue

            logs.append({
                "timestamp": timestamp,
                "level": level,
                "message": message
            })

    return logs, malformed_count


def calculate_statistics(logs):
    total_logs = len(logs)

    level_counts = Counter(log["level"] for log in logs)

    error_messages = [
        log["message"]
        for log in logs
        if log["level"] == "ERROR"
    ]

    top_errors = Counter(error_messages).most_common(3)

    return total_logs, level_counts, top_errors


def errors_per_minute(logs):
    error_logs = [log for log in logs if log["level"] == "ERROR"]

    buckets = {}

    for log in error_logs:
        minute = log["timestamp"].replace(second=0, microsecond=0)
        buckets[minute] = buckets.get(minute, 0) + 1

    return buckets


def filter_logs(logs, level=None, start_time=None, end_time=None):
    filtered = logs

    if level:
        filtered = [log for log in filtered if log["level"] == level]

    if start_time:
        filtered = [log for log in filtered if log["timestamp"] >= start_time]

    if end_time:
        filtered = [log for log in filtered if log["timestamp"] <= end_time]

    return filtered


def main():
    file_path = "sample.log"

    logs, malformed_count = parse_log_file(file_path)

    print("------ LOG ANALYSIS ------\n")

    print("Malformed lines skipped:", malformed_count)

    total_logs, level_counts, top_errors = calculate_statistics(logs)

    print("\nTotal valid log entries:", total_logs)

    print("\nCount per log level:")
    for level, count in level_counts.items():
        print(level + ":", count)

    print("\nTop 3 ERROR messages:")
    if top_errors:
        for message, count in top_errors:
            print(message + " ->", count, "times")
    else:
        print("No ERROR logs found.")

    print("\nErrors per minute:")
    error_buckets = errors_per_minute(logs)
    for minute, count in error_buckets.items():
        print(minute, "->", count, "errors")


if __name__ == "__main__":
    main()