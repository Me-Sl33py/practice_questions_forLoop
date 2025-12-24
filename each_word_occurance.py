sentence = input("Enter a sentence: ")

words = sentence.lower().split()

word_count = {}

for i in words:
    word_count[i] = word_count.get(i, 0) + 1

for i in sorted(word_count):
    print(f"{i}: {word_count[i]}")
