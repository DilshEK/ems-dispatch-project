import csv
import random
import datetime

NUM_CALLS = 100
NUM_AMBULANCES = 10

def generate_calls():
    rows = []
    base_time = datetime.datetime(2025, 1, 1, 0, 0, 0)
    for i in range(NUM_CALLS):
        timestamp = base_time + datetime.timedelta(minutes=random.randint(0, 1440))
        lat = round(random.uniform(6.85, 6.95), 4)
        lon = round(random.uniform(79.85, 79.95), 4)
        priority = random.choice([1, 2, 3])
        service_time = random.randint(10, 30)
        rows.append([i, timestamp, lat, lon, priority, service_time])
    with open("data/ems_calls.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["call_id", "timestamp", "lat", "lon", "priority", "service_time"])
        writer.writerows(rows)

def generate_ambulances():
    rows = []
    for i in range(NUM_AMBULANCES):
        lat = round(random.uniform(6.85, 6.95), 4)
        lon = round(random.uniform(79.85, 79.95), 4)
        rows.append([i, lat, lon, "idle"])
    with open("data/ambulance_status.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ambulance_id", "lat", "lon", "status"])
        writer.writerows(rows)

if __name__ == "__main__":
    generate_calls()
    generate_ambulances()
    print("✅ Synthetic EMS data created under /data/")
