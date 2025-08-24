class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def has_path_sum(root, target_sum):
    if not root:
        return False
    if not root.left and not root.right:
        return root.val == target_sum
    return has_path_sum(root.left, target_sum - root.val) or has_path_sum(root.right, target_sum - root.val)

# Example usage: create tree and call function
