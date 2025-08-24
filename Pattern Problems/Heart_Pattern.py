n = 6
for i in range(n//2, n, 2):
    for j in range(1, n-i, 2):
        print(" ", end="")
    for j in range(i+1):
        print("*", end="")
    for j in range(n-i):
        print(" ", end="")
    for j in range(i+1):
        print("*", end="")
    print()
for i in range(n, -1, -1):
    for j in range(n-i):
        print(" ", end="")
    for j in range(2*i-1):
        print("*", end="")
    print()
