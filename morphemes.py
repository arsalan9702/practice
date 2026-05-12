words = ["unhappiness", "replayed", "international"]

prefixes = ["un", "re", "inter"]
suffixes = ["ness", "ed", "al"]

for word in words:
    print("\nWord: ",word)

    prefix = ""
    root = word
    suffix = ""

    for p in prefixes:
        if word.startswith(p):
            prefix = p
            root = word[len(p):]
            break

    for s in suffixes:
        if word.endswith(s):
            suffix = s
            root = root[:-len(s)]
            break

    if prefix:
        print(prefix, "-> Bound Morpheme")

    print(root, "-> Free Morpheme")

    if suffix:
        print(suffix, "-> Bound Morpheme")
