def mod_exp(base, exp, mod):
    result = 1
    base %= mod
    while exp > 0:
        if exp % 2 == 1:
            result = (result * base) % mod
        base = (base * base) % mod
        exp //= 2
    return result

if __name__ == "__main__":
    print(mod_exp(2, 10, 1000))  # Output: 24
