import math

day = 1

with open(f"./day_{day}_data.txt") as data_file:
    data = data_file.read()

ids = [int(id) for id in data.splitlines()]

id_count = {}

for id in ids:
    id_count[id] = id_count.get(id, 0) + 1


most_to_least = sorted(id_count, key=id_count.get, reverse=True)

answer_1 = math.prod(most_to_least[:3])
print(answer_1)


answer_2 = math.prod(most_to_least[-3:])
print(answer_2)
