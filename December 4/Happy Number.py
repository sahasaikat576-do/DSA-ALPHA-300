
class Solution(object):
    def isHappy(self, n):
        seen = set()
        sum = 0

        while sum != 1:
            sum = 0

            while n > 0:
                digit = n % 10
                n = n // 10
                sum = sum + (digit * digit)

            if sum in seen:
                return False

            seen.add(sum)
            n = sum

        return True
