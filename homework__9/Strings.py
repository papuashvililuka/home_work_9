# Task 3: Strings

text = input('Enter a sentence: ')

# Lowercase და Uppercase
print('\nLowercase:')
print(text.lower())

print('\nUppercase:')
print(text.upper())

# რამდენჯერ გვხვდება 'o'
count_o = text.count('o')
print(f'\nCount of "o": {count_o}')

# 'Python' → 'Java' ჩაანაცვლე
new_text = text.replace('Python', 'Java')
print(f'Replaced text: {new_text}')

# სიტყვებად გაყოფა
words = text.split()
print(f'\nSplit into words: {words}')

# სიტყვების შეერთება ტირით
joined_text = '-'.join(words)
print(f'Joined with hyphen: {joined_text}')
