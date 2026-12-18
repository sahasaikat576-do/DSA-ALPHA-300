
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def josephus(n, k):

    head = Node(1)
    tail = head

    for i in range(2, n + 1):
        new_node = Node(i)
        tail.next = new_node
        tail = new_node

    tail.next = head

    current = head
    previous = tail

    while current.next != current:

        for i in range(k - 1):
            previous = current
            current = current.next

        previous.next = current.next
        current = previous.next

    return current.data


print(josephus(5, 2))
