x = int(input())
y = int(input())
z = int(input())

if x <= y <= z:
    smallest, big, biggest = x, y, z
elif x <= z <= y:
    smallest, big, biggest = x, z, y
elif y <= x <= z:
    smallest, big, biggest = y, x, z
elif y <= z <= x:
    smallest, big, biggest = y, z, x
elif z <= x <= y:
    smallest, big, biggest = z, x, y
else:
    smallest, big, biggest = z, y, x

print(smallest, big, biggest)


