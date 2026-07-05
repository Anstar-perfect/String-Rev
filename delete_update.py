word = input('Enter a string: ')
index = int(input('Enter the index of the character to be deleted: '))
if index <0 or index >= len(word):
    print('Invalid index. Please enter a valid index.')
else:
    updated = word[:index] + word[index+1:]
    print('Your string is:')
    print(updated)

word = input('Enter a string: ')
index = int(input('Enter the index of the character to be updated: '))
if index <0 or index >= len(word):
    print('Invalid index. Please enter a valid index.')
else:
    char = input('Enter the character to be updated: ')
    #word.replace(word[index],'')
    word = word[:index] + char + word[index+1:]
    print('Your string is:')
    print(word)    