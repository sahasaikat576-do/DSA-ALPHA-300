class Solution(object):
    def merge(self, head1, head2):

        if head1 is None:
            return head2

        if head2 is None:
            return head1

        # Break first circular list
        tail1 = head1
        while tail1.next != head1:
            tail1 = tail1.next

        tail1.next = None

        # Break second circular list
        tail2 = head2
        while tail2.next != head2:
            tail2 = tail2.next

        tail2.next = None

        # Merge two sorted linear lists
        dummy = Node(0)
        tail = dummy

        p = head1
        q = head2

        while p and q:

            if p.data <= q.data:
                tail.next = p
                p = p.next
            else:
                tail.next = q
                q = q.next

            tail = tail.next

        if p:
            tail.next = p
        else:
            tail.next = q

        # Find final tail
        tail = dummy.next

        while tail.next:
            tail = tail.next

        # Restore circular connection
        head = dummy.next
        tail.next = head

        return head
