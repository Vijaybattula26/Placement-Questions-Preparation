from collections import defaultdict, deque

def alien_order(words):
    graph = defaultdict(set)
    in_degree = {c:0 for word in words for c in word}

    for i in range(len(words)-1):
        w1, w2 = words[i], words[i+1]
        for c1, c2 in zip(w1, w2):
            if c1 != c2:
                if c2 not in graph[c1]:
                    graph[c1].add(c2)
                    in_degree[c2] += 1
                break
        else:
            if len(w2) < len(w1):
                return ""

    queue = deque([c for c in in_degree if in_degree[c] == 0])
    order = []
    while queue:
        c = queue.popleft()
        order.append(c)
        for nei in graph[c]:
            in_degree[nei] -= 1
            if in_degree[nei] == 0:
                queue.append(nei)
    if len(order) < len(in_degree):
        return ""
    return "".join(order)

if __name__ == "__main__":
    words = ["wrt", "wrf", "er", "ett", "rftt"]
    print(alien_order(words))
