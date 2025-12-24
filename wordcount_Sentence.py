ask_Sentence = input('enter a full sentence : ').lower()
individual_list = list()
spliting = ask_Sentence.split(' ')
word_count = 0
for i in spliting:
    word_count += 1
    individual_list.append(i)


remove_duplicate = set(individual_list)
print(word_count, ' i count of original words : ')
print(f'After removing the dublicate words, unique words count is : {len(remove_duplicate)}')