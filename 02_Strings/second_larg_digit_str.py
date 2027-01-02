# leetcode :https://leetcode.com/problems/second-largest-digit-in-a-string
# 
class Solution:
    def secondHighest(self, s: str) -> int:
        digit = set()

        for ch in s:
            if ch.isdigit():
                digit.add(int(ch))
        if len(digit)<2 :
            return -1
        return sorted(digit)[-2]


        