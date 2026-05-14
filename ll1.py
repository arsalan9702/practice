stack = ['$', 'S']

inp = input("Enter string: ") + '$'

table = {
    ('S', 'a') : 'aA',
    ('A', 'b') : 'bB',
    ('B', 'c') : 'c'
}

while len(stack)>0:
    top = stack.pop()
    current = inp[0]

    print("Stack: ",stack, " Input: ",inp)

    if top==current:
        inp = inp[1:]
    elif (top, current) in table:
        prod = table[(top, current)]

        for ch in reversed(prod):
            stack.append(ch)
    else:
        print("Rejected")
        break

else:
    if inp=='':
        print("Accepted")
    else:
        print("Rejected")
