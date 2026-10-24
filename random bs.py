
import random
target=random.randint(1,10)
try:
    guess=int(input('Guess'))
except IndexError :
 print('out of range')
 guess=int(input('Guess'))
while guess!=target :
 print('wrong')
 guess=int(input('Guess'))
 break
print('you got it')






