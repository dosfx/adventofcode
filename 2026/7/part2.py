from collections import deque

from aoc_lib import Matrix, Vector2, ZERO


with open("input.txt") as f:
    lines = deque(f.readlines())

last_points = -1
points: dict[str, Vector2] = dict()
while len(points) > last_points:
    last_points = len(points)
    for _ in range(len(lines)):
        line = lines.popleft()
        chunks = line.strip().split(" ")
        label = chunks[0]
        plabel = points.get(label)
        if chunks[2] == "at":
            coords = chunks[3].split(",")
            points[label] = Vector2(int(coords[0]), int(coords[1]))
            continue
        if chunks[2] == "between":
            l1 = chunks[3]
            l2 = chunks[5]
            p1 = points.get(l1)
            p2 = points.get(l2)
            if p1 is not None and p2 is not None:
                points[label] = Vector2((p1.x + p2.x) // 2, (p1.y + p2.y) // 2)
                continue
            if plabel is not None and p1 is not None:
                points[l2] = (plabel * 2) - p1
                continue
            if plabel is not None and p2 is not None:
                points[l1] = (plabel * 2) - p2
                continue
        else:
            from_label = chunks[4]
            pfrom = points.get(from_label)
            coords = chunks[2].split(",")
            diff = Vector2(int(coords[0]), int(coords[1]))
            if pfrom is not None:
                points[label] = pfrom + diff
                continue
            if plabel is not None:
                points[from_label] = plabel - diff
                continue
        lines.append(line)

build: list[list[Vector2]] = list()
columns: dict[str, int] = dict()
xcolumn: list[Vector2] = list()
last_column: list[Vector2] = list()

def set_var(label: str, coef: Vector2) -> None:
    if label == "X":
        xcolumn[-1] = coef
        return
    if not label in columns:
        columns[label] = len(columns)
        for row in build:
            row.append(ZERO)
    build[-1][columns[label]] = coef

for line in lines:
    chunks = line.strip().split(" ")
    build.append([ZERO for _ in range(len(columns))])
    xcolumn.append(ZERO)
    last_column.append(ZERO)
    label = chunks[0]
    if chunks[2] == "at":
        # LABEL is at x,y
        continue
    elif chunks[2] == "between":
        # LABEL is between A and B
        # 2 * label - a - b = 0
        a = chunks[3]
        b = chunks[5]
        last = Vector2(0, 0)
        if label in points:
            last -= points[label] * 2
        else:
            set_var(label, Vector2(2, 2))
        if a in points:
            last += points[a]
        else:
            set_var(a, Vector2(-1, -1))
        if b in points:
            last += points[b]
        else:
            set_var(b, Vector2(-1, -1))
        last_column[-1] = last
    else:
        # LABEL is x,y from A
        # label - a = x,y
        a = chunks[4]
        coords = chunks[2].split(",")
        last = Vector2(int(coords[0]), int(coords[1]))
        if label in points:
            last -= points[label]
        else:
            set_var(label, Vector2(1, 1))
        if a in points:
            last += points[a]
        else:
            set_var(a, Vector2(-1, -1))
        last_column[-1] = last

xbuild: list[list[float]] = list()
ybuild: list[list[float]] = list()
for row in build:
    xrow: list[float] = list()
    yrow: list[float] = list()
    for cell in row:
        xrow.append(cell.x)
        yrow.append(cell.y)
    xbuild.append(xrow)
    ybuild.append(yrow)
for i, cell in enumerate(xcolumn):
    xbuild[i].append(cell.x)
    ybuild[i].append(cell.y)
for i, cell in enumerate(last_column):
    xbuild[i].append(cell.x)
    ybuild[i].append(cell.y)

xmatrix = Matrix(xbuild)
ymatrix = Matrix(ybuild)

print("xmat")
xmatrix.forward_elimination()
print("ymat")
ymatrix.forward_elimination()

xfinal = xmatrix.at(xmatrix.width - 1, xmatrix.height - 1) / xmatrix.at(xmatrix.width - 2, xmatrix.height - 1)
yfinal = ymatrix.at(ymatrix.width - 1, ymatrix.height - 1) / ymatrix.at(ymatrix.width - 2, ymatrix.height - 1)
print(xfinal, yfinal)
print(str(int(xfinal)) + "," + str(int(yfinal)))
