import csv
from dispatch_policies import nearest_ambulance

# --- Load data from CSV files ---
def load_csv(path):
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        return [row for row in reader]

# --- Run Simulation ---
def run_simulation():
    # 1️⃣ Load data
    calls = load_csv("data/ems_calls.csv")
    ambulances = load_csv("data/ambulance_status.csv")

    # 2️⃣ Convert string data to proper numeric types
    for call in calls:
        call["lat"] = float(call["lat"])
        call["lon"] = float(call["lon"])
        call["service_time"] = int(call["service_time"])

    for amb in ambulances:
        amb["lat"] = float(amb["lat"])
        amb["lon"] = float(amb["lon"])
        amb["status"] = "idle"

    # 3️⃣ Simulation variables
    total_response_time = 0
    handled_calls = 0

    # 4️⃣ Simulation loop
    for call in calls:
        amb, dist = nearest_ambulance(call, ambulances)
        if amb is None:
            continue

        travel_speed = 0.8  # km per minute (~48 km/h)
        response_time = dist / travel_speed
        total_response_time += response_time
        handled_calls += 1

        amb["status"] = "busy"
        amb["lat"], amb["lon"] = call["lat"], call["lon"]
        amb["status"] = "idle"

    # 5️⃣ Results
    if handled_calls > 0:
        avg_response = total_response_time / handled_calls
        print(f" Simulation complete: {handled_calls} calls handled")
        print(f" Average response time: {avg_response:.2f} minutes")
    else:
        print("⚠️ No calls were handled (check data)")

# --- Run directly ---
if __name__ == "__main__":
    run_simulation()
