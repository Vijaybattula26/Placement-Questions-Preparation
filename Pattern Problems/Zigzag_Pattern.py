n = 9
for i in range(1, n+1):
    if ((i + 1) % 4 == 0) or (i % 4 == 0):
        print("*", end=" ")
    else:
        print(" ", end=" ")
