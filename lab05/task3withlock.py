import threading
import time

account_balance = 1000
balance_lock = threading.Lock()

def withdraw():
    global account_balance
    balance_lock.acquire()
    temp = account_balance
    time.sleep(0.1)
    temp -= 100
    account_balance = temp
    balance_lock.release()

threads = []

for i in range(3):
    thread = threading.Thread(target=withdraw)
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

print("Final Balance With Lock =", account_balance)