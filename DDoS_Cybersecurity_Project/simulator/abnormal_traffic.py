
import csv
import random
from datetime import datetime, timedelta

# =====================================
# ABNORMAL TRAFFIC SIMULATOR
# =====================================

TOTAL_REQUESTS = 200

SIMULATED_IPS = [
    f"198.51.100.{number}"
    for number in range(1, 11)
]

traffic_records = []

print("=" * 45)
print("     ABNORMAL TRAFFIC SIMULATOR")
print("=" * 45)

print("\nGenerating artificial traffic patterns...\n")

start_time = datetime.now()

for request_number in range(1, TOTAL_REQUESTS + 1):

    ip_address = random.choice(SIMULATED_IPS)

    # Artificial requests concentrated in a short period
    timestamp = start_time + timedelta(
        milliseconds=random.randint(0, 5000)
    )

    record = {
        "request_id": request_number,
        "ip_address": ip_address,
        "timestamp": timestamp.strftime(
            "%Y-%m-%d %H:%M:%S.%f"
        ),
        "status": random.choice([200, 200, 429, 503]),
        "traffic_type": "ABNORMAL"
    }

    traffic_records.append(record)

# =====================================
# SAVE DATA
# =====================================

with open(
    "abnormal_traffic.csv",
    "w",
    newline=""
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=traffic_records[0].keys()
    )

    writer.writeheader()
    writer.writerows(traffic_records)

print("=" * 45)
print("SIMULATION COMPLETED")
print("=" * 45)

print("Total requests:", len(traffic_records))
print("Unique simulated IPs:", len(set(
    record["ip_address"]
    for record in traffic_records
)))

print("File saved: abnormal_traffic.csv")
