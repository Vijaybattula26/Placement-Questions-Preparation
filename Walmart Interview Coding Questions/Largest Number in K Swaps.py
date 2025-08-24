def largest_number_k_swaps(s, k):
    max_num = [s]

    def helper(s, k, idx):
        if k == 0 or idx == len(s):
            if s > max_num[0]:
                max_num = s
            return
        max_char = max(s[idx:])
        if max_char != s[idx]:
            k -= 1
        for i in range(len(s)-1, idx-1, -1):
            if s[i] == max_char:
                s_list = list(s)
                s_list[idx], s_list[i] = s_list[i], s_list[idx]
                helper("".join(s_list), k, idx+1)

    helper(s, k, 0)
    return max_num[0]

if __name__ == "__main__":
    print(largest_number_k_swaps("129814999", 4))
