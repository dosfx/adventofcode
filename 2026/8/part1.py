with open("input.txt") as f:
    seed = f.readline().split(":")[1].strip()
    start = int(f.readline().split(":")[1].strip())
    length = int(f.readline().split(":")[1].strip())
generate = "_" + seed
step = 0
while len(generate) < start + length:
    generate += generate[step + step + 1:step:-1]
    step += 1
print(generate[start:start + length])