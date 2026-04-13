import threading
import time

account_balance = 1000

def withdraw():
    global account_balance
    temp = account_balance
    time.sleep(0.1)
    temp -= 100
    account_balance = temp

threads = []

for i in range(3):
    thread = threading.Thread(target=withdraw)
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

print("Final Balance Without Lock =", account_balance)