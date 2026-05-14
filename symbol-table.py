loc = int(input("Enter starting address: "), 16)
n = int(input("Enter number of lines: "))

symtab = {}

start = loc

print("\nEnter program lines: \n")

for i in range(n):
    line = input().split()

    if len(line)==3:
        label = line[0]

        if label != '-':
            symtab[label] = format(loc, '04X')

        opcode = line[1]

    else:
        opcode = line[0]

    loc += 3

length = loc-start

print("\nSYMBOL TABLE: ")
for k,v in symtab.items():
    print(k, v)

print("\nH record: ")
print("H^PG^" + format(start, '04X') + "^" + format(length, '04X'))

print("\nE record: ")
print("E^" + format(start, '04X'))