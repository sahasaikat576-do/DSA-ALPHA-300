
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class MyQueue:

    def __init__(self):
        self.front = None
        self.rear = None

    # Insert at rear
    def enqueue(self, value):

        new_node = Node(value)

        if self.front is None:
            self.front = new_node
            self.rear = new_node
            return

        self.rear.next = new_node
        self.rear = new_node

    # Delete from front
    def dequeue(self):

        if self.front is None:
            return -1

        value = self.front.data

        self.front = self.front.next

        if self.front is None:
            self.rear = None

        return value

    # Get front element
    def peek(self):

        if self.front is None:
            return -1

        return self.front.data

    # Check empty
    def isEmpty(self):

        return self.front is None

# Driver code
q = MyQueue()

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

print(q.peek())       # 10
print(q.dequeue())    # 10
print(q.dequeue())    # 20
print(q.isEmpty())    # False
