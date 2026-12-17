direc = input('Count up or down:')
if direc == 'up':
    top = input('Enter a top number:')
    top = int(top)
    for i in range(1,top + 1,+1):
        print(i)
elif direc == 'down':
    bottom = input('Enter a number below 20:')
    bottom = int(bottom)
    for i in range(20,bottom-1,-1):
        print(i)
else:
    print('I do not undersatnd')
    