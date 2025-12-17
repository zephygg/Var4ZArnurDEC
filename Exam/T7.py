zzz = str(input("Provide a string. \n"))
x = 0
zzz = zzz.lower()
for ch in zzz:
    if ch == "a" or ch == "e" or ch == "i" or ch == "u" or ch == "o":
        x = x+1
print(x)