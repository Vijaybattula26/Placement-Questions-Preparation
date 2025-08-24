class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

def merge_sort(head):
    if not head or not head.next:
        return head
    def get_mid(head):
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow
    mid = get_mid(head)
    right = mid.next
    mid.next = None
    left = merge_sort(head)
    right = merge_sort(right)
    return merge(left, right)

def merge(l1, l2):
    dummy = Node(0)
    curr = dummy
    while l1 and l2:
        if l1.val < l2.val:
            curr.next, l1 = l1, l1.next
        else:
            curr.next, l2 = l2, l2.next
        curr = curr.next
    curr.next = l1 if l1 else l2
    return dummy.next

# Build linked list and call merge_sort on head
