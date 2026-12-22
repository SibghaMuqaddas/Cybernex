
import csv
from collections import Counter
from datetime import datetime
from pathlib import Path

# =====================================
# DDOS DETECTION ENGINE
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

NORMAL_FILE = BASE_DIR / "simulator" / "normal_traffic.csv"
ABNORMAL_FILE = BASE_DIR / "simulator" / "abnormal_traffic.csv"

REQUEST_THRESHOLD = 10
TIME_WINDOW_SECONDS = 5


# =====================================
# LOAD DATA
# =====================================

def load_traffic(filename):

    records = []

    with open(filename, "r", newline="") as file:

        reader = csv.DictReader(file)

        for row in reader:
            records.append(row)

    return records


# =====================================
# ANALYZE TRAFFIC
# =====================================

def analyze_traffic(records, dataset_name):

    print("\n" + "=" * 50)
    print("ANALYZING:", dataset_name)
    print("=" * 50)

    ip_counts = Counter(
        record["ip_address"] for record in records
    )

    timestamps = [
        datetime.strptime(
            record["timestamp"],
            "%Y-%m-%d %H:%M:%S.%f"
        )
        if "." in record["timestamp"]
        else datetime.strptime(
            record["timestamp"],
            "%Y-%m-%d %H:%M:%S"
        )
        for record in records
    ]

    if not timestamps:
        print("No traffic records found.")
        return []

    duration = (
        max(timestamps) - min(timestamps)
    ).total_seconds()

    duration = max(duration, 0.001)

    total_requests = len(records)

    request_rate = total_requests / duration

    suspicious_ips = []

    for ip, count in ip_counts.items():

        if count > REQUEST_THRESHOLD:
            suspicious_ips.append(ip)

    print("Total requests:", total_requests)
    print("Unique IP addresses:", len(ip_counts))
    print("Observed duration:", round(duration, 3), "seconds")
    print("Average requests per second:", round(request_rate, 2))

    print("\nIP ACTIVITY")

    for ip, count in ip_counts.most_common():

        status = (
            "SUSPICIOUS"
            if count > REQUEST_THRESHOLD
            else "NORMAL"
        )

        print(f"{ip}: {count} requests - {status}")

    print("\nFINAL CLASSIFICATION")

    if request_rate > 20 or suspicious_ips:

        print("HIGH TRAFFIC RISK")
        print("Unusual traffic patterns detected.")

    else:

        print("NORMAL TRAFFIC")
        print("No configured threshold was exceeded.")

    return suspicious_ips


# =====================================
# MAIN
# =====================================

def main():

    print("=" * 50)
    print("       DDOS DETECTION ENGINE")
    print("=" * 50)

    normal_records = load_traffic(NORMAL_FILE)

    abnormal_records = load_traffic(ABNORMAL_FILE)

    normal_suspicious = analyze_traffic(
        normal_records,
        "NORMAL TRAFFIC DATA"
    )

    abnormal_suspicious = analyze_traffic(
        abnormal_records,
        "ABNORMAL TRAFFIC DATA"
    )

    print("\n" + "=" * 50)
    print("       DETECTION SUMMARY")
    print("=" * 50)

    print(
        "Normal dataset suspicious IPs:",
        len(normal_suspicious)
    )

    print(
        "Abnormal dataset suspicious IPs:",
        len(abnormal_suspicious)
    )

    print("\nDetection analysis completed.")


if __name__ == "__main__":
    main()

