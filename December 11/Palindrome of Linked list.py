
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


def isPalindrome(head):

    if head is None:
        return True

    left = head
    right = head

    # Reach the tail
    while right.next:
        right = right.next

    # Compare from both ends
    while left != right and left.prev != right:

        if left.data != right.data:
            return False

        left = left.next
        right = right.prev

    return True
