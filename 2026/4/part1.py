def check(program: str, barcode: str) -> bool:
    prog_list = list(program)
    for i, c in enumerate(program):
        if len(barcode) <= i:
            return True
        if c != barcode[i]:
            if barcode[i] == "?":
                continue
            if c == "?":
                prog_list[i] = barcode[i]
            else:
                return False
    return check("".join(prog_list), barcode[len(program):])

total = 0
with open("input.txt") as f:
    for line in f.readlines():
        line = line.strip()
        program = "?"
        while len(program) <= len(line):
            if check(program, line):
                total += len(program)
                break
            program = program + "?"
print(total)