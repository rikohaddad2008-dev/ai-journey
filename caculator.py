while True:
 x=float(input("pick a number"))
 y=float(input("pick a number"))
 no=input("what do you want to do with with these numbers?"
  "(you can +,-,*,/,power: )")
 if no=="+" :
  print(f'{x+y} ')
 elif no =="-" :
    print(f'{x-y}')
 elif no =="*" :
  print(f'{x*y}')
 elif no == "/" :
  if y==0:
    print('no')
  else:
    print(f'{x/y}',1)
 elif no=="power" :
  pow=float(input("to what power"))
  print(f'x is {round(x**pow,1)} and y is {round(y**pow,1)}')
 else :
  print("no")



