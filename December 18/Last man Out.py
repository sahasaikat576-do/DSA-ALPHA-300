class Solution(object):
    def findTheWinner(self, n, k):

        class Node:
            def __init__(self, data):
                self.data = data
                self.next = None

        # Create the circular linked list
        head = Node(1)
        tail = head

        for i in range(2, n + 1):
            new_node = Node(i)
            tail.next = new_node
            tail = new_node

        # Connect last node to first node
        tail.next = head

        # Initialize pointers
        current = head
        previous = tail

        # Eliminate every k-th person
        while current.next != current:

            for i in range(k - 1):
                previous = current
                current = current.next

            # Delete current node
            previous.next = current.next

            # Move to next node
            current = previous.next

        return current.data

        
