import nltk 
from nltk import CFG
from nltk.tree import TreePrettyPrinter
from nltk.parse import ChartParser

grammar = CFG.fromstring("""
S -> NP VP

NP -> Det N
NP -> Det N PP
NP -> 'I' 

VP -> V NP
VP -> VP PP

PP -> P NP

Det -> 'the'
N -> 'man' | 'telescope'
V -> 'saw'
P -> 'with'                                                   
""")

sentence = "I saw the man with the telescope".split()

parser = ChartParser(grammar)

trees = list(parser.parse(sentence))

print("Number of trees: ", len(trees))

for i, tree in enumerate(trees):
    print("\nParse tree", i+1)
    print(tree)

    print(TreePrettyPrinter(tree).text())

if len(trees)>1:
    print("\nSentence is ambiguous")
