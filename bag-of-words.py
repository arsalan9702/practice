sentences = [
    "I love NLP",
    "NLP is interesting",
    "I love python"
]

tokenized = []

for sentence in sentences:
    words = sentence.split()
    tokenized.append(words)

vocab = set()

for words in tokenized:
    for word in words:
        vocab.add(word)

print("Vocabulary: ")
print(vocab)


bow_matrix = []

for words in tokenized:
    row = []

    for word in vocab:
        row.append(words.count(word))

    bow_matrix.append(row)

print("\nBag of Words matrix: ")
for row in bow_matrix:
    print(row)
