import threading
import time

def worker(data_part, results):
    results.append(sum(data_part))


# ---------------- MAIN ----------------
if __name__ == "__main__":

    data = [i for i in range(10000000)]
    results = []

    start_time = time.time()

    t1 = threading.Thread(target=worker, args=(data[:5000000], results))
    t2 = threading.Thread(target=worker, args=(data[5000000:], results))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    total = sum(results)

    end_time = time.time()

    print("Parallel Execution Time:", end_time - start_time)