
counts: dict[int, int] = dict()
with open("input.txt") as f:
    for line in f:
        num = int(line.strip())
        count = counts.get(num, 0)
        counts[num] = count + 1
sortem = [(c, n) for n, c in counts.items()]
sortem = sorted(sortem)
l = len(sortem)
a = sortem[0][1]
b = sortem[1][1]
c = sortem[2][1]
print(a, b, c, a * b * c)