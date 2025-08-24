from collections import deque

def spiral_order(root):
    if not root:
        return []
    result = []
    dq = deque([root])
    leftToRight = True
    while dq:
        level_size = len(dq)
        level = []
        for _ in range(level_size):
            node = dq.popleft()
            level.append(node.val)
            if node.left:
                dq.append(node.left)
            if node.right:
                dq.append(node.right)
        if not leftToRight:
            level.reverse()
        result.extend(level)
        leftToRight = not leftToRight
    return result

# Build tree and test as needed
