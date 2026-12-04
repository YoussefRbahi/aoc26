with open("./day_4_data.txt") as data_file:
    task_data = data_file.read()


# task_data = """r?b?gbrgbr
# ?rv
# o??v???y
# ??bg?v??
# ??b?????
# ???"""

codes = task_data.splitlines()


def is_repeating(color_list, wildcard) -> bool:
    repeated_color = color_list[0]
    for i in color_list:
        if i == repeated_color or i == wildcard:
            pass
        elif repeated_color == wildcard:
            repeated_color = i
        else:
            return False
    return True


def smallest_pattern_size(code):
    found = False
    for i in range(len(code)):
        found = True
        for j in range(i + 1):
            if not is_repeating(code[j :: i + 1], "?"):
                found = False
                break

        if found:
            return i + 1


total = 0
for code in codes:
    total += smallest_pattern_size(code)


print("Part 1: ", total)


big_code = "".join(codes)

print("Part 2:", smallest_pattern_size(big_code))
