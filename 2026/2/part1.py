waypoints = { c: n for n, c in enumerate("roygbv")}

with open("input.txt") as f:
    program = f.readline()

total = 0
last = 0
for c in program:
    cur = waypoints[c]
    diff = cur - last
    if diff > 0:
        total += diff
    else:
        total += (diff + 6)
    last = cur

print(total)