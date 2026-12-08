
class Solution(object):
    def swapPairs(self, head):

        if head is None or head.next is None:
            return head

        first = head
        second = head.next

        while second:
            temp = first.val
            first.val = second.val
            second.val = temp

            first = second.next

            if first:
                second = first.next

        return head
