def find_pairs_with_duplicates(nums, target):
    counts = {}
    pairs = []
    for num in nums:
        complement = target - num
        if counts.get(complement, 0) > 0:
            pairs.append((complement, num))
            counts[complement] -= 1
        else:
            counts[num] = counts.get(num, 0) + 1
    return pairs

if __name__ == "__main__":
    nums = [1, 5, 7, -1, 5]
    target = 6
    print(find_pairs_with_duplicates(nums, target))
