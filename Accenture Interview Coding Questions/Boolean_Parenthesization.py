def count_ways(expr):
    n = len(expr)
    dp = {}
    def ways(i, j, isTrue):
        key = (i, j, isTrue)
        if key in dp:
            return dp[key]
        if i > j:
            return 0
        if i == j:
            if isTrue:
                return 1 if expr[i] == 'T' else 0
            else:
                return 1 if expr[i] == 'F' else 0
        ans = 0
        for k in range(i+1, j, 2):
            lt = ways(i, k-1, True)
            lf = ways(i, k-1, False)
            rt = ways(k+1, j, True)
            rf = ways(k+1, j, False)
            if expr[k] == '&':
                ans += lt * rt if isTrue else lt*rf + lf*rt + lf*rf
            elif expr[k] == '|':
                ans += lt*rt + lt*rf + lf*rt if isTrue else lf*rf
            elif expr[k] == '^':
                ans += lt*rf + lf*rt if isTrue else lt*rt + lf*rf
        dp[key] = ans
        return ans
    return ways(0, n-1, True)

# Input: expr = "T|F"
