import re
from collections import Counter, defaultdict
from datetime import datetime

LOG_PATTERN = re.compile(
    r"\[(?P<time>.*?)\]\s+(?P<level>INFO|WARNING|ERROR|CRITICAL)\s+(?P<message>.*)"
)

def parse_log(file_path):
    entries = []
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            match = LOG_PATTERN.match(line.strip())
            if match:
                data = match.groupdict()
                data["time"] = datetime.fromisoformat(data["time"])
                entries.append(data)
    return entries

def analyze(entries):
    levels = Counter()
    hourly_activity = Counter()
    errors = []

    for e in entries:
        levels[e["level"]] += 1
        hour = e["time"].strftime("%Y-%m-%d %H:00")
        hourly_activity[hour] += 1

        if e["level"] in ("ERROR", "CRITICAL"):
            errors.append(e["message"])

    return levels, hourly_activity, Counter(errors)

def detect_anomalies(hourly_activity):
    avg = sum(hourly_activity.values()) / max(len(hourly_activity), 1)
    anomalies = {
        hour: count
        for hour, count in hourly_activity.items()
        if count > avg * 2
    }
    return anomalies

def main():
    print("📊 Log File Analyzer & Anomaly Detector — Day 67\n")
    path = input("Enter log file path: ").strip()

    entries = parse_log(path)
    if not entries:
        print("No valid log entries found.")
        return

    levels, hourly_activity, error_messages = analyze(entries)
    anomalies = detect_anomalies(hourly_activity)

    print("\n📌 Log Level Summary")
    for lvl, count in levels.items():
        print(f"{lvl}: {count}")

    print("\n⏱ Peak Activity (Top 5 Hours)")
    for hour, count in hourly_activity.most_common(5):
        print(f"{hour} → {count} events")

    print("\n🚨 Anomalies (Error Spikes)")
    if anomalies:
        for hour, count in anomalies.items():
            print(f"{hour} → {count} events ⚠️")
    else:
        print("No anomalies detected.")

    print("\n🔥 Most Common Errors")
    for msg, count in error_messages.most_common(5):
        print(f"{count}× {msg}")

if __name__ == "__main__":
    main()
