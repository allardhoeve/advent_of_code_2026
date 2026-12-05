#!/usr/bin/env python3
import re
import sys
from collections import deque
from itertools import product
from typing import List, Iterable


class Operation:
    _value = None

    def __init__(self, instruction: str, *args, **kwargs) -> None:
        self.instruction = instruction
        self.parse_instruction()

    def __repr__(self):
        return self.instruction

    def execute(self, value: int) -> int:
        raise NotImplementedError()

    def parse_instruction(self):
        raise NotImplementedError()

    def assert_numeric(self, value):
        if not value.isnumeric():
            raise ValueError(f"Instruction for {self.__class__.__name__} should be numeric, got {self.instruction}")


class Append(Operation):
    def parse_instruction(self):
        self.assert_numeric(self.instruction)
        self._value = int(self.instruction)

    def execute(self, value: int) -> int:
        return int(str(value) + str(self._value))


class Backspace(Operation):
    def parse_instruction(self):
        pass

    def execute(self, value: int) -> int:
        if value <= 9:
            return 0

        return int(str(value)[:-1])


class Octal(Operation):
    def parse_instruction(self):
        pass

    def execute(self, value: int) -> int:
        return int(oct(int(value))[2:])


class Divide(Operation):
    def parse_instruction(self):
        if not self.instruction.startswith("/"):
            raise ValueError(f"Instruction for Divide should start with /, got {self.instruction}")

        self.assert_numeric(self.instruction[1:])
        self._value = int(self.instruction[1:])

        if self._value == 0:
            raise ValueError(f"Can never divide by zero, got {self.instruction}")

    def execute(self, value: int) -> int:
        return int(value / self._value)


class Multiply(Operation):
    def parse_instruction(self):
        if not self.instruction.startswith("*"):
            raise ValueError(f"Instruction for Multiply should start with *, got {self.instruction}")

        self.assert_numeric(self.instruction[1:])
        self._value = int(self.instruction[1:])

    def execute(self, value: int) -> int:
        return value * self._value


class Replace(Operation):
    _value = None

    def parse_instruction(self):
        if "->" not in self.instruction:
            raise ValueError(f"Instruction for Replace should contain -> , got {self.instruction}")

        self._value = self.instruction.split("->", 1)
        self.assert_numeric(self._value[0])
        self.assert_numeric(self._value[1])

    def execute(self, value: int) -> int:
        return int(str(value).replace(self._value[0], self._value[1]))



def operation_factory(instruction):
    if instruction == "bksp":
        return Backspace(instruction)

    if instruction == "oct":
        return Octal(instruction)

    if instruction.isnumeric():
        return Append(instruction)

    if instruction[0] == "/" and instruction[1:].isnumeric():
        return Divide(instruction)

    if instruction[0] == "*" and instruction[1:].isnumeric():
        return Multiply(instruction)

    if "->" in instruction:
        return Replace(instruction)

    raise ValueError(f"Unrecognized instruction {instruction}")


def parse_instruction_set(instructions: str) -> List[Operation]:
    matches = re.findall(r"\[([^]]+)]", instructions)
    return [operation_factory(match) for match in matches]


def execute_operations(operations: Iterable[Operation]) -> int:
    value = 0
    for operation in operations:
        value = operation.execute(value)
    return value


def part1(operations):
    def get_all_combinations():
        yield from product(operations)
        yield from product(operations, repeat=2)
        yield from product(operations, repeat=3)

    values = set()
    for operation_set in get_all_combinations():
        values.add(execute_operations(operation_set))

    print(f"Sum of all {len(values)} unique values is {sum(values)}")


def part2(operations):
    seen_numbers = set()
    num_operations = 0
    numbers_to_process = deque([0])  # we start the double-ended queue with 0

    while numbers_to_process:  # as long as we have unseen numbers to process, we process numbers
        number = numbers_to_process.popleft()

        print(f"Processing {number}")

        for operation in operations:
            num_operations += 1
            value = operation.execute(number)
            if value >= 10000:
                continue

            if value not in seen_numbers:
                # print(f" - {number} -> {operation} -> {value} (NEW!)")
                numbers_to_process.append(value)
            # else:
                # print(f" - {number} -> {operation} -> {value} (seen)")

            seen_numbers.add(value)

    print(f"I've seen {len(seen_numbers)} distinct numbers")
    print(f"I've performed {num_operations} operations")
    print(f"The sum of all reachable numbers is: {sum(seen_numbers)}")






if __name__ == "__main__":
    instructions = "[9] [bksp] [oct] [1->9] [4] [/3] [*7] [*9] [0->7]"
    ops = parse_instruction_set(instructions)

    if len(sys.argv) > 1 and sys.argv[1] == "part1":
        part1(ops)

    elif len(sys.argv) > 1 and sys.argv[1] == "part2":
        part2(ops)

    else:
        print("Usage: " + sys.argv[0] + " [part1|part2]")
        sys.exit(1)



