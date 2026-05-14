grammar={}

n = int(input("Enter number of productions: "))

for _ in range(n):
    nt = input("Enter non-terminal: ")
    prods = input("Enter productions seperated by |: ").split("|")

    grammar[nt] = prods

def first(symbol):
    if not symbol.isupper():
        return {symbol}
    
    result = set()

    for prod in grammar[symbol]:
        result |= first(prod[0])

    return result

s = input("Enter non-terminal to find first: ")
print("FIRST = ", first(s))