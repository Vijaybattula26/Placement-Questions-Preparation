def count_special_numbers(arr):
    special = set()
    for num in arr:
        if arr.count(num) == 1:
            special.add(num)
    return len(special)

if __name__ == "__main__":
    print(count_special_numbers([1,2,3,2,1,4]))
