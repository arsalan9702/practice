from nltk.translate.bleu_score import sentence_bleu

reference = "the cat is sitting on the mat".split()

candidate = "the cat is on the mat".split()

score = sentence_bleu([reference], candidate, weights=(1, 0, 0, 0))

print(round(score, 3))