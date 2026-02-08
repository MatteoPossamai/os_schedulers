import dataclasses

from clock import Clock
from process import Process, ProcessState
from scheduler import Scheduler


@dataclasses.dataclass()
class MLQScheduler(Scheduler):
    n_queues: int
    quant_time: int
    degrate_time: int
    compaction_epoch: int

    epoch_counter: int = dataclasses.field(default=0)
    queues: list[list[Process]] = dataclasses.field(init=False)
    clock: Clock = dataclasses.field(default_factory=Clock)
    time_total_register: dict = dataclasses.field(default_factory=dict)
    all_waiting: bool = dataclasses.field(default=False)

    def __post_init__(self) -> None:
        assert self.n_queues > 0, "Scheduler must have at least a queue"
        self.queues = [[] for _ in range(self.n_queues)]

    def add_process(self, process: Process) -> None:
        self.queues[0].append(process)
        print(f"Added: {process}")
        print(f"Operations: {process.operations}")

    def queue_to_use(self) -> int:
        for i in range(self.n_queues):
            for process in self.queues[i]:
                if process.state == ProcessState.IO and process.sleep_till <= self.clock.time:
                    process.state == ProcessState.WAITING  # type: ignore
                    return i

            if len(self.queues[i]) > 0 and any(not process.state == ProcessState.IO for process in self.queues[i]):
                return i

        if sum(len(q) for q in self.queues) == 0:
            return -1
        else:
            return -2

    def run_process(self) -> None:
        print(f"Time: {self.clock.time}")
        if self.clock.time // self.compaction_epoch > self.epoch_counter:
            self.compact()
            self.epoch_counter += 1

        next_queue = self.queue_to_use()
        if next_queue == -2:
            self.clock.time += 1
            if not self.all_waiting:
                print("All processes doing IO")
                self.all_waiting = True
            return

        print(f"Getting process from queue: {next_queue}")

        self.all_waiting = False
        process = self.queues[next_queue][0]
        print(f"Got process: {process}")
        self.queues[next_queue] = self.queues[next_queue][1:]

        start_time = self.clock.time
        process.schedule(self.quant_time, self.clock)
        end_time = self.clock.time
        print(f"Process run for {end_time - start_time}")

        if process.pid not in self.time_total_register:
            self.time_total_register[process.pid] = 0
        self.time_total_register[process.pid] += end_time - start_time

        if process.state == ProcessState.TERMINATED:
            print(f"Process {process} terminated\n\n")
            return
        elif self.time_total_register[process.pid] >= self.degrate_time:
            print(f"Process {process} was demoted to lower queue: from {
                  next_queue} to {next_queue + 1}")
            self.queues[min(len(self.queues) - 1, next_queue + 1)
                        ].append(process)
        else:
            self.queues[next_queue].append(process)
            print(f"Process {process} back in the queue {next_queue}")

        print()
        print()

    def compact(self) -> None:
        print("Starting compaction")
        print("-----")
        print("From:")
        print(self.queues)
        temp_queue = []
        for queue in self.queues:
            temp_queue.extend(queue)

        self.queues = [[] for _ in range(self.n_queues)]
        self.queues[0] = temp_queue
        print("Compaction termindated")
        print("-----")
        print("To:")
        print(self.queues)

    @property
    def empty(self):
        return self.queue_to_use() == -1
