import enum
import dataclasses
import time

from clock import Clock


class ProcessState(enum.Enum):
    CREATED = enum.auto()
    WAITING = enum.auto()
    RUNNING = enum.auto()
    IO = enum.auto()
    TERMINATED = enum.auto()


@dataclasses.dataclass()
class Operation:
    time: int


class CPUOperation(Operation):
    def __str__(self) -> str:
        return f"CPU: {self.time}"


class IOOperation(Operation):
    def __str__(self) -> str:
        return f"IO: {self.time}"


@dataclasses.dataclass()
class Process:
    pid: int
    operations: list[Operation]
    operations_idx: int = 0
    state: ProcessState = ProcessState.CREATED
    sleep_till: int = -1

    def schedule(self, t: int, clock: Clock) -> None:
        end_time = clock.time + t
        while (self.operations_idx < len(self.operations)) and clock.time < end_time:
            operation: Operation = self.operations[self.operations_idx]
            print(f"Running {operation}")

            if isinstance(operation, CPUOperation):
                self.state = ProcessState.RUNNING

                time_running = min(operation.time, end_time - clock.time)
                time.sleep(time_running / 10)

                if time_running == operation.time:
                    self.operations_idx += 1
                else:
                    operation.time -= end_time - clock.time

                clock.time += time_running
            elif isinstance(operation, IOOperation):
                self.state = ProcessState.IO
                self.sleep_till = clock.time + operation.time
                self.operations_idx += 1
                return
            else:
                raise RuntimeError(
                    "An operation can only be CPU or IO operation")

        if self.operations_idx == len(self.operations):
            self.state = ProcessState.TERMINATED
        else:
            self.state = ProcessState.WAITING

    def __hash__(self):
        return self.pid

    def __eq__(self, other):
        return self.pid == other.pid

    def __str__(self):
        return f"[{self.pid}]"
