

import time

def calculate_total(data):
    total = 0
    for i in data:
        total += i
    return total


# ---------------- MAIN ----------------
if __name__ == "__main__":

    data = [i for i in range(10000000)]

    start_time = time.time()

    result = calculate_total(data)

    end_time = time.time()

    print("Sequential Execution Time:", end_time - start_time)