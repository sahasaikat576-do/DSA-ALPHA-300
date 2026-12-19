class Solution(object):

    def sortList(self, head):

        if head is None:
            return None

        # Break circular connection
        if head.next != head:
            tail = head

            while tail.next != head:
                tail = tail.next

            tail.next = None

        # Base condition
        if head is None or head.next is None:
            return head

        # Find middle
        slow = head
        fast = head
        prev = None

        while fast and fast.next:

            prev = slow
            slow = slow.next
            fast = fast.next.next

        # Divide into two halves
        second = slow
        prev.next = None

        # Recursively sort both halves
        left = self.sortList(head)
        right = self.sortList(second)

        # Merge both sorted halves
        result = self.merge(left, right)

        # Restore circular connection
        tail = result

        while tail.next:
            tail = tail.next

        tail.next = result

        return result

    def merge(self, left, right):

        dummy = Node(0)
        tail = dummy

        while left and right:

            if left.data <= right.data:
                tail.next = left
                left = left.next
            else:
                tail.next = right
                right = right.next

            tail = tail.next

        if left:
            tail.next = left
        else:
            tail.next = right

        return dummy.next
