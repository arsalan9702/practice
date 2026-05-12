import spacy

nlp = spacy.load("en_core_web_sm")

sentence = "lewis quickly completed the assignment beautifully"
doc = nlp(sentence)
words = sentence.split()

print("POS Tags: \n")

for token in doc:
    word = token.text
    if word.endswith("ly"):
        tag = "Adverb"

    elif word.endswith("ed") or word.endswith("ing"):
        tag = "Verb"

    elif word.endswith("ful") or word.endswith("ous"):
        tag = "Adjective"

    elif word.lower() in ["a", "an", "the"]:
        tag = "Article"

    else:
        tag = "Noun"

    print(word, "->", tag)

    print("\nspaCy POS: ", token.pos_)
