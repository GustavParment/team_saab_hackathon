import sys
import json

# Läser in sensordata som Robot Framework sparat under testkörningen
# C#: File.ReadAllText() + JsonSerializer.Deserialize()
with open("sensor_output.json") as f:
    data = json.load(f)

tilt  = data["tilt"]
speed = data["speed"]

print(f"Tilt:  {tilt} degrees")
print(f"Speed: {speed} cm/s")

# Safety rules
# C#: if (tilt > 30 || speed > 50)
if tilt > 30 or speed > 50:
    print("FAIL — safety rule violated")
    sys.exit(1)  # GitLab markerar pipeline som failed

print("PASS — all checks OK")
sys.exit(0)  # GitLab markerar pipeline som passed
