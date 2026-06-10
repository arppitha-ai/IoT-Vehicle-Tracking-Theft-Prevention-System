import pandas as pd
import folium

data = pd.read_csv("../data/location_history.csv")

start_lat = data["Latitude"].iloc[0]
start_lon = data["Longitude"].iloc[0]

vehicle_map = folium.Map(
    location=[start_lat, start_lon],
    zoom_start=15
)

coordinates = []

for _, row in data.iterrows():

    lat = row["Latitude"]
    lon = row["Longitude"]

    coordinates.append((lat, lon))

    color = "green"

    if row["Status"] == "GEOFENCE ALERT":
        color = "red"

    folium.Marker(
        [lat, lon],
        popup=row["Status"],
        icon=folium.Icon(color=color)
    ).add_to(vehicle_map)

folium.PolyLine(
    coordinates,
    weight=5
).add_to(vehicle_map)

folium.Circle(
    radius=300,
    location=[start_lat, start_lon],
    color="blue",
    fill=False
).add_to(vehicle_map)

vehicle_map.save("../dashboard/vehicle_map.html")

print("Map Created Successfully")