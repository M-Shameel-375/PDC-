import threading
import time

condition = threading.Condition()
available_printers = 2

def print_job(job_id):
    global available_printers

    with condition:
        while available_printers == 0:
            print(f"Job {job_id} waiting for printer...")
            condition.wait()

        available_printers -= 1
        print(f"Job {job_id} is printing...")

    time.sleep(2)

    with condition:
        available_printers += 1
        print(f"Job {job_id} completed printing")
        condition.notify()


# ---------------- MAIN ----------------
if __name__ == "__main__":

    threads = []

    for i in range(5):
        t = threading.Thread(target=print_job, args=(i+1,))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    print("All printing jobs completed")