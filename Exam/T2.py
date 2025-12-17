x = int(input("Please, provide a number. \n"))
y = round(x/2)
if x <= 0:
    print("The number is NOT prime.")
else:
    if x % 2 == 0:
        print("The number is NOT prime.")
    else:
        while y >=1:
            if y == 1: 
                print("The number IS prime.")
                break
            if x % y == 0:
                print("The number is NOT prime.")
                break
            y = y - 1

