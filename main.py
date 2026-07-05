word  = 'Hello'
reversed_string = ''

for i in range(len(word)-1,-1,-1):
    reversed_string = reversed_string + word[i]

print('The reversed string is :')
print(reversed_string)