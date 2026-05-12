sports = {
    "team": 3,
    "win": 4,
    "game": 3
}

politics = {
    "election": 4,
    "vote": 3,
    "win": 3
}

sentence = "win team"

words = sentence.split()

vocab = set(list(sports.keys()) + list(politics.keys()))
V = len(vocab)

sports_total = sum(sports.values())
politics_total = sum(politics.values())


sports_prob = 1
politics_prob = 1

for word in words:
    sports_count = sports.get(word, 0)
    politics_count = politics.get(word, 0)

    sports_prob *= (sports_count + 1) / (sports_total + V)
    politics_prob *= (politics_count + 1) / (politics_total + V)

print("Sports probability: ", sports_prob)
print("Politics probability: ", politics_prob)