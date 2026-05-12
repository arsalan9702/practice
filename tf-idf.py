sentence = "NLP is interesting and NLP is useful"

words = sentence.lower().split()

total_words = len(words)

vocab = set()
for word in words:
    vocab.add(word)

table = [["Word", "Count", "TF-IDF"]]

for word in vocab:
    count = words.count(word)
    tf = count/total_words

    table.append([word, count, round(tf, 3)])

for row in table:
    print(row)