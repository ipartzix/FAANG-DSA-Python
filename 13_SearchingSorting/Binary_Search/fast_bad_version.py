# leetcode: https://leetcode.com/problems/first-bad-version/description/?envType=daily-question&envId=2027-01-01
# 278. First Bad Version

# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        left = 1
        right = n
        while left < right:
            mid = left +(right - left) // 2

            if isBadVersion(mid):
                right = mid
            else:
                left = mid+ 1

        return left 