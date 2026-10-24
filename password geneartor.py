import random

uppercase = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
             'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

lowercase = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
             'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

symbols = ['!', '@', '#', '$', '%']
#, '^', '&', '*','_', '+', '-', '=',
   #        '[', ';', ':', "'", '"', ',', '.', '<', '>', '/', '?',
   #        '\\', ]
while True:
    try:
        leng=int(input('how long do u want the password to be'))
        break
    except ValueError:
        print('integers only')
       
a=random.choices(lowercase,k=10)+random.choices(uppercase,k=10)+random.choices(symbols,k=17)+random.choices(numbers,k=10)
f=random.choices(a,k=leng)
f=''.join(f)
print(f)