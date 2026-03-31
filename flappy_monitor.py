import rospy
from std_msgs.msg import String
import json
import sys
import time

result = {}
got_result = False
TIMEOUT = 30  # sekunder

def callback(msg):
    global got_result
    result.update(json.loads(msg.data))
    got_result = True
    rospy.signal_shutdown("Got result")

rospy.init_node('flappy_monitor')
rospy.Subscriber('/flappy/status', String, callback)

start = time.time()
while not got_result and not rospy.is_shutdown():
    if time.time() - start > TIMEOUT:
        print("TIMEOUT — ingen data mottagen från robotdatorn")
        sys.exit(1)
    time.sleep(0.5)

with open("sensor_output.json", "w") as f:
    json.dump(result, f)

print(f"Spelresultat mottaget: {result}")

if result.get("status") == "FAIL":
    sys.exit(1)
sys.exit(0)
