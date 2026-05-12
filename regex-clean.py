import re

text = "Hello! My name is Lewis44. I am 41 years old."

text = text.lower()

text = re.sub(r'\d+', '', text)

text = re.sub(r'[^\w\s]', '', text)

print(text)