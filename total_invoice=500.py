import random

print('    1   2   3   4   5   6   7   8   9   10   11   12')
print('-'*52)
xs=range(1,13)
for x in xs:
 r=range(x,(x*12)+1,x)
 r=list(r)
 

 print(f'{x} : {r}')