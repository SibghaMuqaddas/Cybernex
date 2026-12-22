
import csv
import random
import time
from datetime import datetime

# =====================================
# NORMAL TRAFFIC SIMULATOR
# =====================================

TOTAL_USERS = 20

SIMULATED_IPS = [
    f"192.0.2.{number}"
    for number in range(1, 21)
]

traffic_records = []

print("=" * 45)
print("       NORMAL TRAFFIC SIMULATOR")
print("=" * 45)

print("\nGenerating simulated user requests...\n")

for request_number in range(1, TOTAL_USERS + 1):

    ip_address = random.choice(SIMULATED_IPS)

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    response_status = random.choice([200, 200, 200, 200, 404])

    record = {
        "request_id": request_number,
        "ip_address": ip_address,
        "timestamp": timestamp,
        "status": response_status,
        "traffic_type": "NORMAL"
    }

    traffic_records.append(record)

    print(
        f"Request {request_number}: "
        f"IP={ip_address} | "
        f"Status={response_status}"
    )

    time.sleep(0.2)

# =====================================
# SAVE TRAFFIC DATA
# =====================================

with open(
    "normal_traffic.csv",
    "w",
    newline=""
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=traffic_records[0].keys()
    )

    writer.writeheader()
    writer.writerows(traffic_records)

print("\n" + "=" * 45)
print("SIMULATION COMPLETED")
print("=" * 45)

print("Total requests:", len(traffic_records))
print("Unique simulated IPs:", len(set(
    record["ip_address"]
    for record in traffic_records
)))

print("File saved: normal_traffic.csv")
