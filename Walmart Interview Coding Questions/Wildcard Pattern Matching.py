def is_match(text, pattern):
    dp = [[False] * (len(pattern)+1) for _ in range(len(text)+1)]
    dp[0] = True

    for j in range(1, len(pattern)+1):
        if pattern[j-1] == "*":
            dp[j] = dp[j-1]

    for i in range(1, len(text)+1):
        for j in range(1, len(pattern)+1):
            if pattern[j-1] == text[i-1] or pattern[j-1] == "?":
                dp[i][j] = dp[i-1][j-1]
            elif pattern[j-1] == "*":
                dp[i][j] = dp[i][j-1] or dp[i-1][j]
    return dp[-1][-1]

if __name__ == "__main__":
    print(is_match("aa", "a*"))
