class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def detect_loop_length(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            length = 1
            slow = slow.next
            while slow != fast:
                slow = slow.next
                length += 1
            return length
    return 0

# Example usage: Build linked list with loop and pass head
