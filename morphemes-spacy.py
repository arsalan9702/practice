import spacy

nlp = spacy.load("en_core_web_sm")

words = ["unhappiness", "replayed", "international"]

prefixes = ["un", "re", "inter"]
suffixes = ["ness", "ed", "al"]

for word in words:
    doc = nlp(word)

    for token in doc:
        print("Lemma: ", token.lemma_)
        print("Morphology: ", token.morph)
