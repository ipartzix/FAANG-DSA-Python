# leetcode : https://leetcode.com/problems/replace-all-digits-with-characters/description/
#1844. Replace All Digits with Characters 

class Solution:
    def replaceDigits(self, s: str) -> str:
        s = list(s)

        for i in range(1, len(s), 2):
            s[i] = chr(ord(s[i - 1]) + int(s[i]))

        return "".join(s)