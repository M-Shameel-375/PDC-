import multiprocessing
import threading
import os
import random

def program_thread(program_name, students):
    total = sum(students)
    print(program_name,
          "| PID:", os.getpid(),
          "| TID:", threading.get_ident(),
          "| Total Marks:", total)

def department_process(dept_name):
    print("\nDepartment:", dept_name, "| PID:", os.getpid())

    students = [random.randint(50, 100) for _ in range(5)]

    t1 = threading.Thread(target=program_thread,
                          args=("BS", students))
    t2 = threading.Thread(target=program_thread,
                          args=("MS", students))
    t3 = threading.Thread(target=program_thread,
                          args=("PHD", students))

    t1.start()
    t2.start()
    t3.start()

    t1.join()
    t2.join()
    t3.join()

if __name__ == "__main__":
    p1 = multiprocessing.Process(target=department_process,
                                 args=("Computer Science",))
    p2 = multiprocessing.Process(target=department_process,
                                 args=("Software Engineering",))
    p3 = multiprocessing.Process(target=department_process,
                                 args=("Data Science",))

    p1.start()
    p2.start()
    p3.start()

    p1.join()
    p2.join()
    p3.join()
