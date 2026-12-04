from aoc_lib import StrGrid

grid = StrGrid.from_file("input.txt")

count = 0
size = grid.width
for s in range(1, size):
    for x in range(size - s):
        for y in range(size - s):
            if (grid.at(x, y) == "#" and grid.at(x + s, y) == "#" and
                grid.at(x, y + s) == "#" and grid.at(x + s, y + s) == "#"):
                count += 1
print(count)