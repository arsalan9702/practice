keywords = ["int", "float", "char", "switch"]

s = input("Enter token: ")

state=0
i=0

while i<len(s):
    ch = s[i]

    #start state
    if state==0:
        if ch.isalpha() or ch=='_':
            state=1
        elif ch.isdigit():
            state=2
        else:
            state = -1
            break

    #state identifier
    elif state==1:
        if ch.isalnum() or ch=='_':
            state=1
        else:
            state = -1
            break

    #state integer
    elif state==2:
        if ch.isdigit():
            state=2
        elif ch=='.':
            state=3
        else:
            state = -1
            break

    #state float
    elif state==3:
        if ch.isdigit():
            state=3
        else:
            state = -1
            break

    i += 1

if state==1:
    if s in keywords:
        print("Keyword")
    else:
        print("Identifier")

elif state==2:
    print("Integer")

elif state==3:
    print("Float")

else:
    print("Invalid")

