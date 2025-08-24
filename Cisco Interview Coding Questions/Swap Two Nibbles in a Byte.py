def swap_nibbles(x):
    return ((x & 0x0F) << 4 | (x & 0xF0) >> 4)

if __name__ == "__main__":
    print(swap_nibbles(100))
