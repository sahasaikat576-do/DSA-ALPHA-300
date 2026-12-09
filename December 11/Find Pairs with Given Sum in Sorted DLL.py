
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


def findPairs(head, target):

    if head is None:
        return

    left = head
    right = head

    # Reach the tail
    while right.next:
        right = right.next

    while left != right and left.prev != right:

        total = left.data + right.data

        if total == target:

            print(left.data, right.data)

            left = left.next
            right = right.prev

        elif total < target:

            left = left.next

        else:

            right = right.prev
