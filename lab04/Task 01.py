import os
import time
from multiprocessing import Process

def registration_service():
    counter = 0
    for i in range(5):
        counter += 1
        print("Registration Service - PID:", os.getpid(), "- Request", counter)
        time.sleep(1)

def billing_service():
    counter = 0
    for i in range(5):
        counter += 1
        print("Billing Service - PID:", os.getpid(), "- Request", counter)
        time.sleep(1)

def order_service():
    counter = 0
    for i in range(5):
        counter += 1
        print("Order Service - PID:", os.getpid(), "- Request", counter)
        time.sleep(1)

if __name__ == "__main__":
    p1 = Process(target=registration_service)
    p2 = Process(target=billing_service)
    p3 = Process(target=order_service)

    p1.start()
    p2.start()
    p3.start()

    p1.join()
    p2.join()
    p3.join()
