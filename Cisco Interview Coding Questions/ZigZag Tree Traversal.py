from collections import deque

def zigzag_traversal(root):
    if not root:
        return []
    result = []
    nodes = deque([root])
    left_to_right = True
    while nodes:
        level_size = len(nodes)
        level = []
        for _ in range(level_size):
            node = nodes.popleft()
            level.append(node.val)
            if node.left:
                nodes.append(node.left)
            if node.right:
                nodes.append(node.right)
        if not left_to_right:
            level.reverse()
        result.extend(level)
        left_to_right = not left_to_right
    return result
