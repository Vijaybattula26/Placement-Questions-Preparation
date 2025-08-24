def max_circular_subarray_sum(nums):
    max_kadane = curr_max = nums[0]
    min_kadane = curr_min = nums[0]
    total = nums[0]
    for num in nums[1:]:
        curr_max = max(num, curr_max + num)
        max_kadane = max(max_kadane, curr_max)
        curr_min = min(num, curr_min + num)
        min_kadane = min(min_kadane, curr_min)
        total += num
    if max_kadane < 0:
        return max_kadane
    return max(max_kadane, total - min_kadane)

if __name__ == "__main__":
    print(max_circular_subarray_sum([1,-2,3,-2]))
