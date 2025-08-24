def is_k_palindrome(s, k):
    def lcs(X, Y):
        m = len(X)
        n = len(Y)
        dp = [[0]*(n + 1) for _ in range(m + 1)]
        for i in range(m):
            for j in range(n):
                if X[i] == Y[j]:
                    dp[i+1][j+1] = dp[i][j] + 1
                else:
                    dp[i+1][j+1] = max(dp[i][j+1], dp[i+1][j])
        return dp[m][n]
    n = len(s)
    l = lcs(s, s[::-1])
    return (n - l) <= k

if __name__ == "__main__":
    print(is_k_palindrome("abcdeca", 2))
