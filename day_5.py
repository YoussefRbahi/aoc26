import re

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

print(values)

print("Part 1:", sum(values))
