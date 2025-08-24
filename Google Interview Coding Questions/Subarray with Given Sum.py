def subarray_given_sum(arr, target):
    curr_sum = 0
    start = 0
    for i in range(len(arr)):
        curr_sum += arr[i]
        while curr_sum > target and start <= i:
            curr_sum -= arr[start]
            start += 1
        if curr_sum == target:
            print("Subarray found from index", start, "to", i)
            return
    print("No subarray found")

if __name__ == "__main__":
    arr = [1, 4, 20, 3, 10, 5]
    target = 33
    subarray_given_sum(arr, target)
