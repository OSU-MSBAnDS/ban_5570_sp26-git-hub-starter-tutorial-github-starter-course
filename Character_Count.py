###----Character count code practice ----###
print('To count the occurrence of a spicific character in a string,')
what = input('enter the character you would like to count? \n')
string = input('Enter the string of interest: ')
count = 0
for i in string:
    if what == i:
        count += 1
print('The character' , what , 'has appeared' , count , 'times.')