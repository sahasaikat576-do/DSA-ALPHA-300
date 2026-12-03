class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def insertAtHead(head, val):

    new_node = Node(val)

    new_node.next = head

    head = new_node

    return head
