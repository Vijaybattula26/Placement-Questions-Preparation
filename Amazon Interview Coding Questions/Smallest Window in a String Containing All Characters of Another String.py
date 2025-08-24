def smallest_window(s, t):
    from collections import Counter
    need = Counter(t)
    missing = len(t)
    start = end = i = 0
    res = (0, float('inf'))
    for j, c in enumerate(s, 1):
        missing -= need[c] > 0
        need[c] -= 1
        if missing == 0:
            while i < j and need[s[i]] < 0:
                need[s[i]] += 1
                i += 1
            if j - i < res[1] - res[0]:
                res = (i, j)
    return s[res[0]:res[1]] if res[1] != float('inf') else ""

if __name__ == "__main__":
    print(smallest_window("ADOBECODEBANC", "ABC"))
