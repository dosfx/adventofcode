from math import sqrt
import sys

from aoc_lib import DIRECTIONS, IntGrid, Vector2


with open("example.txt") as f:
    links: dict[int, set[int]] = dict()
    while (line := f.readline()) != "":
        line = line.strip()
        first, rest = line.split("-")
        first_num = int(first)
        if first_num not in links:
            links[first_num] = set()
        for other in rest.split(","):
            other_num = int(other)
            links[first_num].add(other_num)
            if other_num not in links:
                links[other_num] = set()
            links[other_num].add(first_num)

sys.setrecursionlimit(len(links.keys()) + 10)

size = int(sqrt(len(links.keys())))
grid = IntGrid.from_size(size, size, -1)

def check(p: Vector2, more: bool = True) -> bool:
    if grid.atp(p) == -1:
        return True
    count = 0
    around = set(links[grid.atp(p)])
    for d in DIRECTIONS:
        v = grid.atp_none(p + d)
        if v == None:
            continue
        count += 1
        if v == -1:
            continue
        around.add(v)
        if more and not check(p + d, False):
            return False
    return len(around) <= count

def strcell(x: int, y: int) -> str:
    v = grid.at(x, y)
    return "x" if v == -1 else str(v)

def step(index: int, remain: set[int]) -> None:
    if len(remain) == 0:
        print(grid.at(size// 2, size // 2))
        print(grid)
        exit()
    p = Vector2(index % size, index // size)
    for num in list(remain):
        grid.setp(p, num)
        remain.remove(num)
        if check(p):
            step(index + 1, remain)
        remain.add(num)
    grid.setp(p, -1)

step(0, set(links.keys()))
print("BAD")