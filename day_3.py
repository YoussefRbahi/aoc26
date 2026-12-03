with open("./day_3_data.txt") as data_file:
    task_data = data_file.read()

forest_matrix = [list(i) for i in task_data.splitlines()]

## Part 1:

# straight_squares = 0

# for i in range(len(forest_matrix)):
#     for j in range(len(forest_matrix[i])):
#         if forest_matrix[i][j] == "#":
#             step = 1
#             while step < len(forest_matrix[i]) - j and step < len(forest_matrix) - i:
#                 if (
#                     "#"
#                     == forest_matrix[i + step][j]
#                     == forest_matrix[i][j + step]
#                     == forest_matrix[i + step][j + step]
#                 ):
#                     straight_squares += 1
#                 step += 1

# print("Part 1 =", straight_squares)


## Parts 1 + 2:

straight_squares = 0
rotated_squares = 0
for i in range(len(forest_matrix)):
    for j in range(len(forest_matrix[i])):
        step = 1

        while step < len(forest_matrix[i]) - j and step < len(forest_matrix) - i:
            r = 1
            if (
                forest_matrix[i][j]
                == "#"
                == forest_matrix[i][j + step]
                == forest_matrix[i + step][j]
                == forest_matrix[i + step][j + step]
            ):
                straight_squares += 1
            while r < step:
                if (
                    forest_matrix[i][j + r]
                    == "#"
                    == forest_matrix[i + r][j + step]
                    == forest_matrix[i + step - r][j]
                    == forest_matrix[i + step][j + step - r]
                ):
                    rotated_squares += 1
                r += 1
            step += 1

print("Part 1:", straight_squares)
print("Part 2:", straight_squares + rotated_squares)
