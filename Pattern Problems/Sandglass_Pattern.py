n = 5
for i in range(n):
    print(" " * i + "* " * (n - i))
for i in range(n-2, -1, -1):
    print(" " * i + "* " * (n - i))
