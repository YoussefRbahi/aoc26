day = 1

with open(file=("./day_" + str(day) + "_data.txt")) as data_file:
    data = data_file.read()

ids = [int(id) for id in data.splitlines()]

id_count = {}

for id in ids:
    id_count[id] = id_count.get(id, 0) + 1


most_to_least = sorted(id_count, key=id_count.get, reverse=True)

answer_1 = most_to_least[0] * most_to_least[1] * most_to_least[2]
print(answer_1)

least_to_most = most_to_least[::-1]

answer_2 = least_to_most[0] * least_to_most[1] * least_to_most[2]
print(answer_2)


# inverted_list = []

# for id in id_count.items():
#     inverted_list.append((id[1], id[0]))

# inverted_list.sort(reverse=True)

# part1_answer = inverted_list[0][1] * inverted_list[1][1] * inverted_list[2][1]
# print(part1_answer)

# inverted_list.sort()

# part2_answer = inverted_list[0][1] * inverted_list[1][1] * inverted_list[2][1]
# print(part2_answer)
