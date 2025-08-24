class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def max_path_sum_between_special_nodes(root):
    max_sum = float('-inf')
    
    def dfs(node):
        nonlocal max_sum
        if not node:
            return 0
        
        left = dfs(node.left)
        right = dfs(node.right)
        
        if node.left and node.right:
            max_sum = max(max_sum, left + right + node.val)
            return max(left, right) + node.val
        
        if node.left:
            return left + node.val
        if node.right:
            return right + node.val
        
        return node.val
    
    dfs(root)
    return max_sum

# Example usage would require building a tree and calling the function
