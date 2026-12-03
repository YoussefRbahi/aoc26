day = 2

with open(f"./day_{day}_data.txt") as data_file:
    task_data = data_file.read()


letters_map = "roygbv"

# task_data = "rrrgoyrrgb"
## Version 3 is the best, and it's not even close

# Version 1: Subtract the first letter's value from the second, and add to the distance depending on the result.
# Had to deal with with i ==0 and separately. Could also append the starting letter to the end and use range(len(data) - 1) instead, but that's even clunkier.


distance = 0

for i in range(len(task_data)):
    if i == 0:
        step = (
            letters_map.index(task_data[i]) - 0
        )  # 0 is just the index of r in letters_map
    else:
        step = letters_map.index(task_data[i]) - letters_map.index(task_data[i - 1])

    if step > 0:
        distance += step
    if step <= 0:
        distance += len(letters_map) + step

print("Part 1 =", distance)

# Version 2.1:
# Start already at at the first position, then compare that with next one, and if it's not same, increase its index in letters_map by 1 and compare again

# distance2 = letters_map.index(task_data[0]) or len(letters_map)

# Version 2.2:
# Similar But append the first item in letters_map instead

distance2 = 0
task_data2 = letters_map[0] + task_data

for i in range(1, len(task_data2)):
    found_it = False
    j = 1
    while found_it == False:
        if letters_map.index(task_data2[i]) == (
            letters_map.index(task_data2[(i - 1)]) + j
        ) % len(letters_map):
            distance2 += j
            found_it = True
        else:
            j += 1

print("Part 1 =", distance2)


# Version 3:  Close to version 2 but cleaner and similar to how the human brain does it.
# Start at 0, increase the distance by 1, and check if you've reached the next letter. If not, keep repeating until you reach it, and then do it again for each letter.


def traverse(data):
    distance = 0
    for i in data:
        distance += 1
        while i != letters_map[distance % len(letters_map)]:
            distance += 1

    return distance


print("Part 1 =", traverse(task_data))

# task_data = "groovyyoyo"

## Part 2:

# Stupid but simple:
sorted_data = (
    ["r"] * task_data.count("r")
    + ["v"] * task_data.count("v")
    + ["b"] * task_data.count("b")
    + ["g"] * task_data.count("g")
    + ["y"] * task_data.count("y")
    + ["o"] * task_data.count("o")
)

print("Part 2 =", traverse(sorted_data))

# Cleanest way
sorted_data = "".join([i * task_data.count(i) for i in "rvbgyo"])

print("Part 2 =", traverse(sorted_data))


# Generalized nested loops
sorted_data = []
for i in letters_map[0] + letters_map[-1:0:-1]:
    for l in range(task_data.count(i)):
        sorted_data.append(i)

print("Part 2 =", traverse(sorted_data))


# Same but with .extend():
sorted_data = []
for i in letters_map[0] + letters_map[-1:0:-1]:
    sorted_data.extend([i] * task_data.count(i))

print("Part 2 =", traverse(sorted_data))

# Same but with list comprehension:
sorted_data = [
    i for i in letters_map[0] + letters_map[-1:0:-1] for _ in range(task_data.count(i))
]


print("Part 2 =", traverse(sorted_data))
