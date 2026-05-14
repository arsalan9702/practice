mnt = []
mdt = []

lines = [
    "PG1 START 1000",
    "M1 MACRO &P1,&P2",
    "LDA $ADD1",
    "$ADD1 STA &P1",
    "STB &P2",
    "ADD &P1",
    "MEND",
    "M1 XYZ1,PQR1",
    "SUB ??",
    "M1 XYZ2,PQR2",
    "END"
]

inside_macro = False

for line in lines:
    word = line.strip().split()

    if len(word)>1 and word[1]=="MACRO":
        mnt.append(word[0])

        inside_macro = True
        continue

    elif "MEND" in word:
        mdt.append("MEND")
        inside_macro = False

    if inside_macro:
        mdt.append(line.strip())

print("NAMTAB")
for i in mnt:
    print(i)

print("\nDEFTAB")
for i in mdt:
    print(i)