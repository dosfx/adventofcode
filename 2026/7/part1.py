from collections import deque

from aoc_lib import Vector2


with open("input.txt") as f:
    lines = deque(f.readlines())

points: dict[str, Vector2] = dict()
while len(lines) > 0 and "SHOVEL" not in points:
    line = lines.popleft()
    chunks = line.strip().split(" ")
    label = chunks[0]
    if chunks[2] == "at":
        coords = chunks[3].split(",")
        points[label] = Vector2(int(coords[0]), int(coords[1]))
        continue
    if chunks[2] == "between":
        p1 = points.get(chunks[3])
        p2 = points.get(chunks[5])
        if p1 is not None and p2 is not None:
            points[label] = Vector2((p1.x + p2.x) // 2, (p1.y + p2.y) // 2)
            continue
    else:
        p = points.get(chunks[4])
        if p is not None:
            coords = chunks[2].split(",")
            points[label] = Vector2(int(coords[0]), int(coords[1])) + p
            continue
    lines.append(line)
shovel = points["SHOVEL"]
print(str(shovel.x) + "," + str(shovel.y))