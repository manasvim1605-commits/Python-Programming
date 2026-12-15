
import pandas as pd

sensor_data = pd.DataFrame({
    "Date": [
        "2026-12-01 09:00",
        "2026-12-01 10:00",
        "2026-12-01 11:00",
        "2026-12-02 09:00",
        "2026-12-02 10:00"
    ],
    "Temperature": [25, 30, 31, 29, 31],
    "Humidity": [65, 70, 58, 63, 31]
})

sensor_data["Date"] = pd.to_datetime(sensor_data["Date"])

# Extracting day, hour, month and year
sensor_data["Day"] = sensor_data["Date"].dt.day
sensor_data["Hour"] = sensor_data["Date"].dt.hour
sensor_data["Month"] = sensor_data["Date"].dt.month
sensor_data["Year"] = sensor_data["Date"].dt.year

print(sensor_data)
