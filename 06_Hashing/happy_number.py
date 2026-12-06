# leetcode : https://leetcode.com/problems/happy-number/?envType=problem-list-v2&envId=math
# 202. Happy Number

class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()

        while n != 1:
            if n in seen:
                return False

            seen.add(n)

            total = 0
            while n > 0:
                digit = n % 10
                total += digit * digit
                n //= 10

            n = total

        return True


class Solution:
    def isHappy(self, n: int) -> bool:

        def getSum(num):
            total = 0
            while num > 0:
                digit = num % 10
                total += digit * digit
                num //= 10
            return total

        slow = n
        fast = getSum(n)

        while fast != 1 and slow != fast:
            slow = getSum(slow)
            fast = getSum(getSum(fast))

        return fast == 1
