# leetcode : https://leetcode.com/problems/reverse-integer/
# 7. Reverse Integer

class Solution:
    def reverse(self, x: int) -> int:
        sign = -1 if x < 0 else 1
        x = abs(x)
        rev = 0

        INT_MAX = 2**31 - 1
        INT_MIN = 2**31

        limit = INT_MAX if sign == 1 else INT_MIN

        while x:
            digit = x % 10
            x //= 10

            # Check overflow BEFORE multiplication
            if rev > limit // 10 or (rev == limit // 10 and digit > limit % 10):
                return 0

            rev = rev * 10 + digit

        return sign * rev
