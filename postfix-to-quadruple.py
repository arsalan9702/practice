stack = []
temp = 1

exp = input("Enter postfix expression: ")

for ch in exp:
    if ch.isalnum():
        stack.append(ch)

    else:
        op2 = stack.pop()
        op1 = stack.pop()

        res = "T" + str(temp)

        print(ch, op1, op2, res)
        stack.append(res)

        temp += 1