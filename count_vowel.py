user_word = input('enter a word to calculate vowel : ').lower()
vowel_Set ={*()}
vowel_count = 0

for i in 'aeiou':
    if i in user_word:
        vowel_Set.add(i)
        count = user_word.count(i)
        vowel_count += count
print(f'total vowel word are {vowel_count}')
print(f'words contains these word : {len(vowel_Set)}')
print(vowel_Set)