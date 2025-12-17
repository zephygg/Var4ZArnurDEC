zzz = list(map(int,input("Please, provide a number list, separated with spaces. \n").split()))
yyy = []
for x in zzz:
    if not yyy or yyy[-1] != x:
        yyy.append(x)
print("Your list is", yyy, "\n")