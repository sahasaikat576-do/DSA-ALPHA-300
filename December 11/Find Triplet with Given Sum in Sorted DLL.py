
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


def findTriplets(head, target):

    if head is None:
        return

    first = head

    while first:

        left = first.next
        right = head

        # Reach the tail
        while right.next:
            right = right.next

        while left and right and left != right and left.prev != right:

            total = first.data + left.data + right.data

            if total == target:

                print(first.data, left.data, right.data)

                left = left.next
                right = right.prev

            elif total < target:

                left = left.next

            else:

                right = right.prev

        first = first.next
