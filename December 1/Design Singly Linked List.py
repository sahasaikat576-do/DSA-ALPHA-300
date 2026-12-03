class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class MyLinkedList:

    def __init__(self):
        self.head = None

    # Add node at the beginning
    def addAtHead(self, val):
        new_node = Node(val)

        new_node.next = self.head
        self.head = new_node

    # Add node at the end
    def addAtTail(self, val):
        new_node = Node(val)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next is not None:
            current = current.next

        current.next = new_node

    # Get value at a particular index
    def get(self, index):
        current = self.head
        count = 0

        while current is not None:
            if count == index:
                return current.data

            current = current.next
            count += 1

        return -1

    # Add node at a particular index
    def addAtIndex(self, index, val):
        if index == 0:
            self.addAtHead(val)
            return

        new_node = Node(val)
        current = self.head
        count = 0

        while current is not None and count < index - 1:
            current = current.next
            count += 1

        if current is None:
            return

        new_node.next = current.next
        current.next = new_node

    # Delete node at a particular index
    def deleteAtIndex(self, index):
        if index < 0 or self.head is None:
            return

        if index == 0:
            self.head = self.head.next
            return

        current = self.head
        count = 0

        while current.next is not None and count < index - 1:
            current = current.next
            count += 1

        if current.next is None:
            return

        current.next = current.next.next

    # Display linked list
    def display(self):
        current = self.head

        while current is not None:
            print(current.data, end=" -> ")
            current = current.next

        print("None")
