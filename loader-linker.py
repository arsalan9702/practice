loc = int(input("Enter starting address: "), 16)
n = int(input("Enter number of lines: "))

symtab = {}
extdef = []
extref = []

for i in range(n):
    line = input().replace(',', ' ').split()

    if "EXTDEF" in line:
        idx = line.index("EXTDEF")

        for j in range(idx+1, len(line)):
            extdef.append(line[j])

    elif "EXTREF" in line:
        idx = line.index("EXTREF")

        for j in range(idx+1, len(line)):
            extref.append(line[j])

    else:
        if len(line)>=2:
            label = line[0]
            opcode = line[1]
            if label != '-' and opcode not in ["START", "END"]:
                symtab[label] = format(loc, '06X')

        loc += 3

print("\nD record: ")
d = "D"
for sym in extdef:
    if sym in symtab:
        d += "^" + sym + "^" + symtab[sym]
print(d)

print("\nR record: ")
r = "R"
for sym in extref:
    if sym in extref:
        r += "^" + sym
print(r)

print("\nLocal Symbol Table:\n")
for k, v in symtab.items():
    print(k, v)

    