text = "this is a simple example of stopword removal in NLP"

stopwords = ["is", "a", "of", "in", "this"]

words = text.lower().split()

cleaned_words = []

for word in words:
    if word not in stopwords:
        cleaned_words.append(word)

cleaned_text = " ".join(cleaned_words)

print("original text: ")
print(text)

print("\nCleaned text:")
print(cleaned_text)
