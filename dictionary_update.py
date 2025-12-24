dictionary = {}
unique_word = set()
user_input = int(input('how many words do you want to add : '))
for i in range(1,user_input+1):
    choice = int(input('press 1 for add\npress 2 for display \npress 3 remove \npress 4 exit\n'))
    if choice == 1:
        word = input('enter a word : ')
        if word in unique_word:
            print(f'{word} already exists')
        else:
            meaning = input('enter the meaning of that word : ')
            dictionary[word]=meaning
            unique_word.add(word)
    elif choice == 2:
        for i, j in dictionary.items():
            print(i,' ',j)
    elif choice == 3:
        word = input('enter a word to remove : ')
        if word not in unique_word:
            print(f'{word} doesnot exist')
        else:
            dictionary.pop(word)
            unique_word.remove(word)
    else:
        break
print(unique_word)


