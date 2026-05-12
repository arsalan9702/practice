import nltk
from nltk.tokenize import sent_tokenize, word_tokenize

text = """
Natural Language Processing is a branch of AI.
It helps computers understand human language.
NLP is widely used in chatbots and translators.
"""

sentences = text.split(".")

print("Sentences: ")
for s in sentences:
    print(s)

words = text.replace(".", "").replace(",", "").split() 

print("\nWords: ")
print(words)

print("\nToken count: ", len(words))
