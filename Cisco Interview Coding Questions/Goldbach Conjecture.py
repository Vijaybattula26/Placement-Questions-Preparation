def goldbach(n):
    if n <= 2 or n % 2 != 0:
        return []
    primes = sieve(n)
    for i in primes:
        if (n - i) in primes:
            return [i, n - i]
    return []

def sieve(num):
    sieve = [True]*(num+1)
    sieve[0], sieve[1] = False, False
    for i in range(2, int(num**0.5)+1):
        if sieve[i]:
            for j in range(i*i, num+1, i):
                sieve[j] = False
    return [i for i, prime in enumerate(sieve) if prime]

if __name__ == "__main__":
    print(goldbach(28))
