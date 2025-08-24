def missing_number(nums):
    n = len(nums) + 1
    total = n * (n+1) // 2
    return total - sum(nums)

if __name__ == "__main__":
    print(missing_number([1,2,4,5]))
