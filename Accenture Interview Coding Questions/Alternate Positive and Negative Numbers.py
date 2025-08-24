def rearrange(arr):
    pos = [x for x in arr if x >= 0]
    neg = [x for x in arr if x < 0]
    res = []
    i = j = 0
    while i < len(pos) and j < len(neg):
        res.append(pos[i])
        res.append(neg[j])
        i += 1
        j += 1
    res.extend(pos[i:])
    res.extend(neg[j:])
    return res

if __name__ == "__main__":
    print(rearrange([1,-2,3,-4,5,-6]))
