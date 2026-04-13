import threading
import time
import random

# Shared temperature variable
temperature_log = 0

def sensor(sensor_name):
    global temperature_log
    reading = random.randint(20, 40)
    temperature_log = reading
    print(sensor_name, "writes temperature =", temperature_log)
    time.sleep(0.1)

# Creating three sensor threads
sensor_threads = []

for i in range(3):
    thread = threading.Thread(target=sensor, args=(f"Sensor-{i+1}",))
    sensor_threads.append(thread)
    thread.start()

# Wait for all threads
for thread in sensor_threads:
    thread.join()

print("Final Temperature Value =", temperature_log)