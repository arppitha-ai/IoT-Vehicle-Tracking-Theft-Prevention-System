import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("../data/location_history.csv")

plt.figure(figsize=(8,5))

plt.plot(
    data["Latitude"],
    marker="o",
    label="Latitude"
)

plt.title("Vehicle Movement Analysis")
plt.xlabel("Location Sample")
plt.ylabel("Latitude")

plt.grid(True)
plt.legend()

plt.savefig("../outputs/vehicle_analysis.png")

print("Analytics Graph Generated")
print("Saved in outputs folder")