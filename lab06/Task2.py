import threading
import time

data_ready = False
condition = threading.Condition()

def consumer(cid):
    global data_ready
    with condition:
        print(f"Consumer-{cid} waiting...")
        while not data_ready:
            condition.wait()
        print(f"Consumer-{cid} received data")

def producer(pid, notify_all=False):
    global data_ready
    time.sleep(1)
    with condition:
        print(f"Producer-{pid} producing...")
        data_ready = True
        if notify_all:
            condition.notify_all()
        else:
            condition.notify()


# ---------------- MAIN ----------------
if __name__ == "__main__":

    c1 = threading.Thread(target=consumer, args=(1,))
    c2 = threading.Thread(target=consumer, args=(2,))
    c3 = threading.Thread(target=consumer, args=(3,))

    c1.start()
    c2.start()
    c3.start()

    p1 = threading.Thread(target=producer, args=(1,))
    p1.start()
    p1.join()

    data_ready = False

    p2 = threading.Thread(target=producer, args=(2, True))
    p2.start()

    c1.join()
    c2.join()
    c3.join()
    p2.join()

    print("Program completed successfully")