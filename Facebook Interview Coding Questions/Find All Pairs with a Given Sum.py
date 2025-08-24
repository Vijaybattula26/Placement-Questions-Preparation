def find_pairs(nums, target):
    seen = set()
    pairs = []
    for num in nums:
        comp = target - num
        if comp in seen:
            pairs.append((comp, num))
        seen.add(num)
    return pairs

if __name__ == "__main__":
    nums = [2, 4, 3, 5, 7, 8, -1]
    print(find_pairs(nums, 7))
