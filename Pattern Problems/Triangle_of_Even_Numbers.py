n = 5
num = 2
for i in range(1, n+1):
    for j in range(i):
        print(num, end=" ")
        num += 2
    print()
