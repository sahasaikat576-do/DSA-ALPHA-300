class Solution(object):
    def reverseList(self, head):

        if head is None or head.next == head:
            return head

        previous = head
        current = head.next
        next_node = None

        while current != head:

            next_node = current.next

            current.next = previous

            previous = current
            current = next_node

        head.next = previous

        return previous
