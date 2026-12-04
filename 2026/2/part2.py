counts: dict[str, int] = dict()
with open("input.txt") as f:
    for c in f.readline().strip():
        counts[c] = counts.get(c, 0) + 1

waypoints = "roygbv"
total = 0
last = 0
while len(counts) > 0:
    cur = last
    while not waypoints[cur] in counts:
        cur = (cur - 1) % 6
    diff = cur - last
    if diff > 0:
        total += diff
    else:
        total += (diff + 6)
    total += (counts[waypoints[cur]] - 1) * 6
    del counts[waypoints[cur]]
    last = cur
print(total)