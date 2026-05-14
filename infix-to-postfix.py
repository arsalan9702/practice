stack = []
postfix = ""

priority={
    '+':1,
    '-':1,
    '*':2,
    '/':2
}

exp = input("Enter infix expression: ")

for ch in exp:
    #operand
    if ch.isalnum():
        postfix += ch

    elif ch=='(':
        stack.append(ch)

    elif ch==')':
        while stack and stack[-1] != '(':
            postfix += stack.pop()

        stack.pop()

    else:
        while stack and stack[-1] != '(' and priority[stack[-1]] >= priority[ch]:
            postfix += stack.pop()

        stack.append(ch)

while stack:
    postfix += stack.pop()

print("Postfix: ", postfix)