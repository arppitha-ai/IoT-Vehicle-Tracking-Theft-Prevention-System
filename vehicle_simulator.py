import csv
import os
from datetime import datetime

# Starting position
vehicle_route = [
    (8.5241, 76.9366),
    (8.5245, 76.9370),
    (8.5250, 76.9380),
    (8.5260, 76.9390),
    (8.5280, 76.9420)
]

SAFE_LAT = 8.5241
SAFE_LON = 76.9366

GEOFENCE_LIMIT = 0.003


def check_geofence(lat, lon):
    distance = ((lat - SAFE_LAT) ** 2 +
                (lon - SAFE_LON) ** 2) ** 0.5

    if distance > GEOFENCE_LIMIT:
        return "GEOFENCE ALERT"

    return "SAFE"


def generate_google_maps_link(lat, lon):
    return f"https://www.google.com/maps?q={lat},{lon}"


def save_log(data):

    file_path = "../data/location_history.csv"

    file_exists = os.path.isfile(file_path)

    with open(file_path, "a", newline="") as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Timestamp",
                "Latitude",
                "Longitude",
                "Status",
                "Maps_Link"
            ])

        writer.writerow(data)


print("\nVehicle Tracking Started\n")

for lat, lon in vehicle_route:

    status = check_geofence(lat, lon)

    maps_link = generate_google_maps_link(lat, lon)

    timestamp = datetime.now()

    print("Latitude :", lat)
    print("Longitude:", lon)
    print("Status   :", status)
    print("Map Link :", maps_link)
    print("-" * 50)

    save_log([
        timestamp,
        lat,
        lon,
        status,
        maps_link
    ])

print("\nTracking Completed")