words = ["playing", "worked", "running", "jumped", "reading"]

stemmed_words = []

for word in words:
    if word.endswith("ing"):
        stem = word[:-3]

    elif word.endswith("ed"):
        stem = word[:-2]

    else:
        stem = word

    stemmed_words.append(stem)

print("Original words: ")
print(words)

print("\nStemmed words: ")
print(stemmed_words)


