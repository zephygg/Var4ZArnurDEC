def fibonacci(n):
  if n <= 1:
    return n
  else:
    return fibonacci(n - 1) + fibonacci(n - 2)
x = int(input("Please provide an index. \n"))
print(fibonacci(x)) 