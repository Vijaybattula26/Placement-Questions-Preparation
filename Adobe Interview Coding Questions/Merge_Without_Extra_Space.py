def merge_without_extra_space(arr1, arr2):
    n, m = len(arr1), len(arr2)
    arr = arr1 + arr2
    arr.sort()
    arr1[:], arr2[:] = arr[:n], arr[n:]
    return arr1, arr2

if __name__ == "__main__":
    arr1 = [1,4,7,8,10]
    arr2 = [2,3,9]
    print(merge_without_extra_space(arr1, arr2))
