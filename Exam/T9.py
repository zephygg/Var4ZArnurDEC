zzz = list(map(int,input("Provide a number list, divided by spaces.\n").split()))
z = 0
for x in zzz:
    if x % 2 == 0:
        z = z + x
print(z)