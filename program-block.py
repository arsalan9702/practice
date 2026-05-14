n = int(input("Enter number of lines: "))

blocktab = {}

current_block = "DEFAULT"

loc = 0

for i in range(n):
    line = input().split()

    if "USE" in line:
        if len(line)>1:
            current_block = line[1]
        else:
            current_block = "DEFAULT"

        if current_block not in blocktab:
            blocktab[current_block] = loc

    else:
        loc += 3

print("\nBLOCK TABLE:")
for k,v in blocktab.items():
    print(k, format(v, '04X'))