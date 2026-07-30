#Count the number of unique words in a sentence using a set.
sentence = "python is easy python is powerful"

words = sentence.split()

print(len(set(words)))
