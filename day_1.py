day = 1

with open(file=("./day_" + str(day) + "_data.txt")) as data_file:
    data = data_file.read()

ids = [int(id) for id in data.splitlines()]

id_count = {}

for id in ids:
    if id not in id_count:
        id_count[id] = 1
    else:
        id_count[id] += 1

inverted_list = []

for id in id_count.items():
    inverted_list.append((id[1], id[0]))

inverted_list.sort(reverse=True)
print(inverted_list)

part1_answer = inverted_list[0][1] * inverted_list[1][1] * inverted_list[2][1]
print(part1_answer)

inverted_list.sort()

part2_answer = inverted_list[0][1] * inverted_list[1][1] * inverted_list[2][1]
print(part2_answer)
