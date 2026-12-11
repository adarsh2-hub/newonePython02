from itertools import groupby
words=["apple","ant","banana","bat","cat","car"]
for letter,group in groupby(words,key=lambda word:word[0]):
    print(letter,list(group))