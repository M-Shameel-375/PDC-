import threading
import os
import time
import random

alert_count = 0
lock = threading.Lock()

def monitor_heart():
    global alert_count
    for i in range(5):
        reading = random.randint(50, 150)  # normal 60-100
        if reading < 60 or reading > 100:
            with lock:
                alert_count += 1
                print("Heart Monitor Alert | PID:", os.getpid(),
                      "| TID:", threading.get_ident(),
                      "| Total Alerts:", alert_count)
        time.sleep(3)

def monitor_oxygen():
    global alert_count
    for i in range(5):
        reading = random.randint(85, 100)  # normal 95-100
        if reading < 95:
            with lock:
                alert_count += 1
                print("Oxygen Monitor Alert | PID:", os.getpid(),
                      "| TID:", threading.get_ident(),
                      "| Total Alerts:", alert_count)
        time.sleep(3)

def monitor_temperature():
    global alert_count
    for i in range(5):
        reading = random.randint(95, 105)  # normal 97-99
        if reading < 97 or reading > 99:
            with lock:
                alert_count += 1
                print("Temperature Monitor Alert | PID:", os.getpid(),
                      "| TID:", threading.get_ident(),
                      "| Total Alerts:", alert_count)
        time.sleep(3)

if __name__ == "__main__":
    t1 = threading.Thread(target=monitor_heart)
    t2 = threading.Thread(target=monitor_oxygen)
    t3 = threading.Thread(target=monitor_temperature)

    t1.start()
    t2.start()
    t3.start()

    t1.join()
    t2.join()
    t3.join()

    print("Final Alert Count:", alert_count)
