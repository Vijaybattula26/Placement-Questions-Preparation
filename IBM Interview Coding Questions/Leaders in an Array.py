def leaders(arr):
    max_from_right = arr[-1]
    leaders_list = [max_from_right]
    for i in range(len(arr)-2, -1, -1):
        if arr[i] > max_from_right:
            max_from_right = arr[i]
            leaders_list.append(max_from_right)
    leaders_list.reverse()
    return leaders_list

if __name__ == "__main__":
    print(leaders([16,17,4,3,5,2]))
