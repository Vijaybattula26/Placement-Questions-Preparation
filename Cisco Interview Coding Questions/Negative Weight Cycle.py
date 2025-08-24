def has_negative_cycle(graph):
    dist = {v: float('inf') for v in graph}
    dist[next(iter(graph))] = 0
    for _ in range(len(graph) - 1):
        for u in graph:
            for v, w in graph[u]:
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
    for u in graph:
        for v, w in graph[u]:
            if dist[u] + w < dist[v]:
                return True
    return False

# graph input format: {vertex: [(neighbor, weight), ...], ...}
