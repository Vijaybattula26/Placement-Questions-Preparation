def is_subset(arr1, arr2):
    set_arr2 = set(arr2)
    return all(elem in set_arr2 for elem in arr1)

if __name__ == "__main__":
    print(is_subset([1,2,3], [2,3,1,4]))
