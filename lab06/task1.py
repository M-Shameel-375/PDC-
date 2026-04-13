import threading

condition = threading.Condition()
turn = 1

def robot_task(robot_id):
    global turn
    with condition:
        while robot_id != turn:
            condition.wait()

        print(f"Robot {robot_id} is assembling...")

        turn += 1
        condition.notify_all()


# ---------------- MAIN ----------------
if __name__ == "__main__":
    threads = []

    for i in range(1, 4):
        t = threading.Thread(target=robot_task, args=(i,))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    print("All robots finished work")