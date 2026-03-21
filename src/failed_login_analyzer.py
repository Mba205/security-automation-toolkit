import json
import os
from collections import Counter

SAMPLE_LOGS = [
    {"timestamp": "2026-03-28T10:00:00Z", "user": "admin", "ip": "192.168.1.10", "status": "failed"},
    {"timestamp": "2026-03-28T10:00:15Z", "user": "admin", "ip": "192.168.1.10", "status": "failed"},
    {"timestamp": "2026-03-28T10:00:30Z", "user": "admin", "ip": "192.168.1.10", "status": "failed"},
    {"timestamp": "2026-03-28T10:01:00Z", "user": "jane", "ip": "203.0.113.50", "status": "failed"},
    {"timestamp": "2026-03-28T10:01:20Z", "user": "jane", "ip": "203.0.113.50", "status": "success"},
    {"timestamp": "2026-03-28T10:02:00Z", "user": "root", "ip": "198.51.100.22", "status": "failed"},
    {"timestamp": "2026-03-28T10:02:20Z", "user": "root", "ip": "198.51.100.22", "status": "failed"},
]

def analyze_failed_logins(logs):
    failed_logs = [log for log in logs if log["status"] == "failed"]

    ip_counter = Counter(log["ip"] for log in failed_logs)
    user_counter = Counter(log["user"] for log in failed_logs)

    suspicious_ips = {ip: count for ip, count in ip_counter.items() if count >= 3}
    suspicious_users = {user: count for user, count in user_counter.items() if count >= 3}

    return {
    "total_logs": len(logs),
    "failed_attempts": len(failed_logs),
    "failed_by_ip": dict(ip_counter),
    "failed_by_user": dict(user_counter),
    "suspicious_ips": suspicious_ips,
    "suspicious_users": suspicious_users,
}

def save_report(report):
    os.makedirs("outputs", exist_ok=True)
    filename = "outputs/failed_login_report.json"
    with open(filename, "w") as file:
        json.dump(report, file, indent=4)
    print(f"Report saved as {filename}")

if __name__ == "__main__":
    report = analyze_failed_logins(SAMPLE_LOGS)

    print("\nFailed Login Analysis Report:")
    print(json.dumps(report, indent=4))

    save_report(report)
