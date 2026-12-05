from collections import deque

with open("input.txt") as f:
    buttons = f.readline().strip().split(" ")

seen = set([0])
queue: deque[tuple[int, tuple[str, ...]]] = deque([(0, ())])

while len(queue) > 0:
    total, seq = queue.popleft()
    for b in buttons:
        if b == "[oct]":
            newtotal = int(format(total, "o"))
        elif b == "[bksp]":
            newtotal = total // 10
        elif b[1] == "*":
            newtotal = total * int(b[2])
        elif b[1] == "/":
            newtotal = total // int(b[2])
        elif b[2] == "-":
            newtotal = int(str(total).replace(b[1], b[4]))
        else:
            newtotal = (total * 10) + int(b[1])
        if newtotal > 9999:
            continue
        if newtotal in seen:
            continue
        seen.add(newtotal)
        newseq = seq + (b,)
        queue.append((newtotal, newseq))

print(sum(seen))