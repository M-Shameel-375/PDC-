import threading
import time

def compute_sum(start, end):
    total = 0
    for i in range(start, end):
        total += i * i
    return total


def sequential_execution():

    start_time = time.time()

    result1 = compute_sum(0, 5000000)
    result2 = compute_sum(5000000, 10000000)

    total = result1 + result2

    end_time = time.time()

    return end_time - start_time


def parallel_execution():

    results = []

    def worker(start, end):
        results.append(compute_sum(start, end))

    start_time = time.time()

    t1 = threading.Thread(target=worker, args=(0, 5000000))
    t2 = threading.Thread(target=worker, args=(5000000, 10000000))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    total = sum(results)

    end_time = time.time()

    return end_time - start_time


# ---------------- MAIN ----------------
if __name__ == "__main__":

    seq_time = sequential_execution()
    par_time = parallel_execution()

    speedup = seq_time / par_time

    print("Sequential Time:", seq_time)
    print("Parallel Time:", par_time)
    print("Speedup:", speedup)

    print("Program completed successfully")