from random import randint, choices

from process import CPUOperation, IOOperation, Process
from scheduler import Scheduler
from mlq_scheduler import MLQScheduler

scheduler: Scheduler = MLQScheduler(3, 10, 10, 30)
processes: list[Process] = []


def create_random_process(pid: int) -> Process:
    operations = []

    for _ in range(1, randint(1, 10)):
        op_type = choices([1, 2], weights=[0.7, 0.3], k=1)
        time = randint(1, 10)

        if op_type[0] == 1:
            operations.append(CPUOperation(time))
        else:
            operations.append(IOOperation(time))

    return Process(pid, operations)


for i in range(10):
    processes.append(
        create_random_process(i)
    )

if __name__ == "__main__":
    process1 = Process(1, [
        CPUOperation(50)
    ])
    process2 = Process(2, [
        CPUOperation(5),
        IOOperation(5),
        CPUOperation(5),
        CPUOperation(15),
    ])
    process3 = Process(3, [
        CPUOperation(5),
        IOOperation(5),
        CPUOperation(10),
        IOOperation(5),
    ])
    scheduler.add_process(process1)
    scheduler.add_process(process2)
    scheduler.add_process(process3)
    print()
    print()

    while not scheduler.empty:
        scheduler.run_process()
