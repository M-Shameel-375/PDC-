import threading

# Shared counter variable
student_count = 0


count_lock = threading.Lock()

def door_entry(door_name):
    global student_count
    for i in range(10):
        count_lock.acquire()          
        student_count += 1            
        count_lock.release()         

# Creating threads for multiple doors
door_threads = []

for i in range(3):
    thread = threading.Thread(target=door_entry, args=(f"Door-{i+1}",))
    door_threads.append(thread)
    thread.start()

# Wait for all threads
for thread in door_threads:
    thread.join()

print("Final Student Count =", student_count)