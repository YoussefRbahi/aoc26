import re
import sys

with open("./day_5_data.txt") as data_file:
    task_data = data_file.read()

buttons = re.findall(r"\[.*?\]", task_data)

values = set()

commands = []

for button in buttons:
    if match := re.fullmatch(r"\[(\d+)\]", button):
        a = match.group(1)

        def append(value: int, a=a):
            return int(str(value) + a)

        commands.append(append)

    elif match := re.fullmatch(r"\[\*(\d+)\]", button):
        a = match.group(1)

        def multiply(value: int, a=a):
            return value * int(a)

        commands.append(multiply)

    elif match := re.fullmatch(r"\[\/(\d+)\]", button):
        a = match.group(1)

        def divide(value: int, a=a):
            return value // int(a)

        commands.append(divide)

    elif match := re.fullmatch(r"\[(\d+)->(\d+)\]", button):
        a, b = match.groups()

        def switch(value: int, a=a, b=b):
            return int(str(value).replace(a, b))

        commands.append(switch)
    elif button == "[oct]":

        def octal(value):
            return int(oct(value)[2:])

        commands.append(octal)
    elif button == "[bksp]":

        def bksp(value):
            return value // 10

        commands.append(bksp)

for i in range(len(commands)):
    value1 = 0
    values.add(value1)
    value1 = commands[i](value1)
    values.add(value1)
    for j in range(len(commands)):
        value2 = commands[j](value1)
        values.add(value2)
        for k in range(len(commands)):
            value3 = commands[k](value2)
            values.add(value3)


print("Part 1:", sum(values))


## Part 2 using recursive DFS

values = set()


def explore(number):
    if number in values:
        return
    values.add(number)
    for command in commands:
        next_number = command(number)
        if next_number > 9999:
            continue

        explore(next_number)


sys.setrecursionlimit(100000)

explore(0)

print("Part 2:", sum(values))


## Part 2 using iterative DFS

visited = {0}
stack = [0]

while stack:
    number = stack.pop()
    for command in commands:
        next_number = command(number)

        if next_number > 9999:
            continue

        if next_number not in visited:
            visited.add(next_number)
            stack.append(next_number)


print("Part 2:", sum(visited))
