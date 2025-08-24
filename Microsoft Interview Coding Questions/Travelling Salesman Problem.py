def tsp(graph, v, pos, visited, n):
    if visited == (1<<n)-1:
        return graph[pos][0]
    ans = float("inf")
    for i in range(n):
        if visited & (1<<i) == 0 and graph[pos][i]:
            ans = min(ans, graph[pos][i] + tsp(graph, v, i, visited|(1<<i), n))
    return ans

# Example usage requires a full graph; usually, dynamic programming/memoization is required for efficiency
