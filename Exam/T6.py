zzz = str(input("Please provide a string. \n"))
yyy = ""
m = 0
for ch in zzz:
    x = ch
    yyy = yyy + zzz[-(m+1)]
    m = m + 1
print(yyy)