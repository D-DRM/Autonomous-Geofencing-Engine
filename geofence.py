import math

def calculate_distance(lat1, lon1, lat2, lon2):
    """
    Calculate the great circle distance between two points 
    on the earth (specified in decimal degrees)
    """
    # Earth radius in kilometers
    R = 6371.0 

    # Convert latitude and longitude to radians
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)

    # Haversine formula
    a = math.sin(dphi / 2)**2 + \
        math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2)**2
    
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c

# CONFIGURATION :
# setting a 'Forbidden Zone' center 
# Example xone: Guindy National Park, Chennai
FORBIDDEN_LAT, FORBIDDEN_LON = 13.0067, 80.2206
RADIUS_LIMIT_KM = 1.0  # 1km radius

def check_vehicle_boundary(v_id, v_lat, v_lon):
    distance = calculate_distance(FORBIDDEN_LAT, FORBIDDEN_LON, v_lat, v_lon)
    
    print(f"Vehicle {v_id} is {round(distance, 2)} km from the restricted center.")
    
    if distance <= RADIUS_LIMIT_KM:
        return f"ALERT: Vehicle {v_id} has breached the geofence"
    else:
        return f"Vehicle {v_id} is in a safe zone."

# TESTING THE ENGINE: 
if __name__ == "__main__":
    # Test 1: A vehicle inside the park
    print(check_vehicle_boundary("TRUCK-01", 13.0070, 80.2210))
    
    print("-" * 30)
    
    # Test 2: A vehicle safely outside (near Tidel Park)
    print(check_vehicle_boundary("TRUCK-02", 12.9894, 80.2487))
    
    # A list of vehicles with their current locations
fleet_locations = [
    {"id": "V-101", "lat": 13.0075, "lon": 80.2215}, # Inside
    {"id": "V-102", "lat": 13.0500, "lon": 80.2500}, # Outside
    {"id": "V-103", "lat": 13.0060, "lon": 80.2200}, # Inside
    {"id": "V-104", "lat": 12.9000, "lon": 80.1000}  # Way Outside
]

print("\n Running Batch Geofence Check: ")
for vehicle in fleet_locations:
    result = check_vehicle_boundary(vehicle["id"], vehicle["lat"], vehicle["lon"])
    print(result)