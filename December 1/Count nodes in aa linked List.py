class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def countNodes(head):

    count = 0
    current = head

    while current is not None:
        count += 1
        current = current.next

    return count
