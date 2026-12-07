from math import sqrt
import sys

from aoc_lib import DIRECTIONS, IntGrid, Vector2


with open("input.txt") as f:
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

LOCK_1 = Vector2(47, 30)
LOCK_2 = Vector2(29, 59)
LOCK_3 = Vector2(56, 35)

def rotate(p: Vector2) -> Vector2:
    c = Vector2(size // 2, size // 2)
    return (p - c).clock + c

def flip(p: Vector2) -> Vector2:
    c = size // 2
    return Vector2(-(p.x - c) + c, p.y)

def finish() -> None:
    p1 = next(grid.findp(1))
    p2 = next(grid.findp(2))
    p3 = next(grid.findp(3))
    target = next(grid.findp(2026))
    for _ in range(4):
        offset = LOCK_1 - p1
        if p2 + offset == LOCK_2 and p3 + offset == LOCK_3:
            ans = target + offset
            print(str(ans.x) + "," + str(ans.y))
        p1 = rotate(p1)
        p2 = rotate(p2)
        p3 = rotate(p3)
        target = rotate(target)
    p1 = flip(p1)
    p2 = flip(p2)
    p3 = flip(p3)
    target = flip(target)
    for _ in range(4):
        offset = LOCK_1 - p1
        if p2 + offset == LOCK_2 and p3 + offset == LOCK_3:
            ans = target + offset
            print(str(ans.x) + "," + str(ans.y))
        p1 = rotate(p1)
        p2 = rotate(p2)
        p3 = rotate(p3)
        target = rotate(target)

def step(index: int, remain: set[int]) -> None:
    if len(remain) == 0:
        finish()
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