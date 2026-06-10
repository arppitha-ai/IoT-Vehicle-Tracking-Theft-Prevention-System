import pandas as pd

data = pd.read_csv("../data/location_history.csv")

print("\nTHEFT MONITORING SYSTEM\n")

for _, row in data.iterrows():

    if row["Status"] == "GEOFENCE ALERT":

        print("🚨 THEFT ALERT DETECTED")
        print("Latitude :", row["Latitude"])
        print("Longitude:", row["Longitude"])
        print("Time     :", row["Timestamp"])
        print("-" * 50)

print("\nMonitoring Completed")