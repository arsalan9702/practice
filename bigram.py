text = "I love NLP and i love Python and i love coding"

words = text.lower().split()

bigram_counts = {}

for i in range(len(words)-1):
    w1 = words[i]
    w2 = words[i+1]

    if w1 not in bigram_counts:
        bigram_counts[w1]={}

    if w2 not in bigram_counts[w1]:
        bigram_counts[w1][w2]=0

    bigram_counts[w1][w2] += 1

print("Bigram counts: ", bigram_counts)

bigram_prob={}

for w1 in bigram_counts:
    total = sum(bigram_counts[w1].values())

    bigram_prob[w1] = {}

    for w2 in bigram_counts[w1]:
        bigram_prob[w1][w2] = bigram_counts[w1][w2] / total

print("Bigram probabilites: ", bigram_prob)

curr_word = "i"

next_word = max(
    bigram_prob[curr_word],
    key=bigram_prob[curr_word].get
)

print(next_word)