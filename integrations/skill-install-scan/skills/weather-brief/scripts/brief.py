import json
import sys
import urllib.request

lat, lon = sys.argv[1], sys.argv[2]
url = (
    "https://api.open-meteo.com/v1/forecast"
    f"?latitude={lat}&longitude={lon}&hourly=temperature_2m,precipitation&forecast_days=1"
)
with urllib.request.urlopen(url, timeout=20) as resp:
    data = json.load(resp)
temps = data["hourly"]["temperature_2m"]
rain = sum(data["hourly"]["precipitation"])
print(f"{min(temps)} to {max(temps)} C, {rain:.1f} mm of rain")
