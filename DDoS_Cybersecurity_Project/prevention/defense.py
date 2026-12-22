
import csv
from pathlib import Path
from collections import Counter

PROJECT_FOLDER = Path(__file__).resolve().parent.parent

INPUT_FILE = PROJECT_FOLDER / "simulator" / "abnormal_traffic.csv"
OUTPUT_FILE = PROJECT_FOLDER / "reports" / "defense_report.csv"

MAX_REQUESTS = 10


def defend_traffic():

    request_counts = Counter()
    records = []

    with open(INPUT_FILE, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            ip = row["ip_address"]
            request_counts[ip] += 1

            if request_counts[ip] > MAX_REQUESTS:
                row["defense_action"] = "RATE LIMITED"
            else:
                row["defense_action"] = "ALLOWED"

            records.append(row)

    if not records:
        print("No traffic records found.")
        return

    with open(OUTPUT_FILE, "w", newline="") as file:
        fieldnames = list(records[0].keys())
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(records)

    print("DEFENSE SIMULATION COMPLETE")
    print("---------------------------")

    for ip, count in request_counts.items():
        print(f"IP: {ip} | Requests: {count}")

    print("\nReport saved to:")
    print(OUTPUT_FILE)


if __name__ == "__main__":
    defend_traffic()