def factorial(x):
    return 1 if x==0 else x*factorial(x-1)

n = 5
for i in range(n):
    print(" "*(n-i), end="")
    for j in range(i+1):
        print(factorial(i)//(factorial(j)*factorial(i-j)), end=" ")
    print()
