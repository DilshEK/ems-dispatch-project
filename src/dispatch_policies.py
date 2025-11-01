import math

def distance(lat1, lon1, lat2, lon2):
    return math.sqrt((lat1 - lat2)**2 + (lon1 - lon2)**2) * 111  # km approx

def nearest_ambulance(call, ambulances):
    """Return nearest idle ambulance"""
    chosen, min_dist = None, float("inf")
    for amb in ambulances:
        if amb["status"] == "idle":
            d = distance(call["lat"], call["lon"], amb["lat"], amb["lon"])
            if d < min_dist:
                chosen, min_dist = amb, d
    return chosen, min_dist
