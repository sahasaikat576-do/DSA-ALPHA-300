class Solution(object):
    def lastRemaining(self, n):

        arr = []

        for i in range(1, n + 1):
            arr.append(i)

        left_to_right = True

        while len(arr) > 1:

            if left_to_right:

                i = 0

                while i < len(arr):
                    arr.pop(i)
                    i += 1

            else:

                i = len(arr) - 1

                while i >= 0:
                    arr.pop(i)
                    i -= 2

            left_to_right = not left_to_right

        return arr[0]

        
