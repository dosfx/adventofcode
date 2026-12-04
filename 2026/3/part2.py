from aoc_lib import StrGrid, Vector2

grid = StrGrid.from_file("input.txt")

count = 0
size = grid.width
for y in range(size - 1):
    for x in range(size - 1):
        p0 = Vector2(x, y)
        if grid.atp_none(p0) != "#":
            continue
        for dy in range(0, size - y):
            for dx in range(1, size - x):
                v = Vector2(dx, dy)
                p1 = p0 + v
                if grid.atp_none(p1) != "#":
                    continue
                v = v.clock
                p2 = p1 + v
                if grid.atp_none(p2) != "#":
                    continue
                v = v.clock
                p3 = p2 + v
                if grid.atp_none(p3) != "#":
                    continue
                count += 1
        # exit()
print(count)