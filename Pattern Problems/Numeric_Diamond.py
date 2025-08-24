n = 5
for i in range(n):
    print(" "*(n-i-1) + "".join(str(x) for x in range(i+1)))
for i in range(n-2, -1, -1):
    print(" "*(n-i-1) + "".join(str(x) for x in range(i+1)))
