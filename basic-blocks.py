n = int(input("Enter number of statements: "))

code = []

for i in range(n):
    code.append(input())

leaders = [1]

for line in code:
    parts = line.split()

    if "JMP" in parts:
        target = int(parts[-1])

        if target not in leaders:
            leaders.append(target)

        curr = int(parts[0])

        if curr+1 <= n and curr+1 not in leaders:
            leaders.append(curr+1)

leaders.sort()

print("\nLeaders: ", leaders)
print("\nBasic blocks:\n")

block = []

for line in code:
    num = int(line.split()[0])

    if num in leaders and block:
        print(block)
        block = []
    
    block.append(line)

print(block)