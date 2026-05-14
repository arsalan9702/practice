left = input("Enter left side: ")
right = input("Enter productions seperated by |: ").split("|")

alpha=[]
beta=[]

for i in right:
    if i.startswith(left):
        alpha.append(i[len(left):])
    else:
        beta.append(i)

print(left, "->", end=" ")
for b in beta:
    print(b + left + "'", end=" | ")
print()

print(left+"'", "->", end=" ")
for a in alpha:
    print( a + left + "'", end=" | ")
print("ε")