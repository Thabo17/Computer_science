name = input('Enter your name:')
num = input('Enter a number:')
num = int(num)
if num<10:
    for i in range(num):
        print(name)
elif num>10:
    for i in range(3):
        print('Too high')