# leetcode :https://leetcode.com/problems/second-largest-digit-in-a-string
#  1796. Second Largest Digit in a String
class Solution:
    def secondHighest(self, s: str) -> int:
        digit = set()

        for ch in s:
            if ch.isdigit():
                digit.add(int(ch))
        if len(digit)<2 :
            return -1
        return sorted(digit)[-2]

# interview solution

class Solution:
    def secondHighest(self, s: str) -> int:
        largest = -1
        second = -1

        for ch in s:
            if ch.isdigit():
                num = int(ch)

                if num > largest:
                    second = largest
                    largest = num

                elif num < largest and num > second:
                    second = num

        return second        