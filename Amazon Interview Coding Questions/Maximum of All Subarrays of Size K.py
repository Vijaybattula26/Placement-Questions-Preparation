from collections import deque

def max_of_subarrays(arr, k):
    dq = deque()
    result = []
    for i, num in enumerate(arr):
        while dq and dq[0] <= i - k:
            dq.popleft()
        while dq and arr[dq[-1]] < num:
            dq.pop()
        dq.append(i)
        if i >= k - 1:
            result.append(arr[dq[0]])
    return result

if __name__ == "__main__":
    print(max_of_subarrays([1,3,-1,-3,5,3,6,7], 3))
