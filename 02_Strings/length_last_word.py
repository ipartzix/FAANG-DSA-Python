# leetcode : https://leetcode.com/problems/length-of-last-word/description/

# 58. Length of Last Word

class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        i = len(s) - 1
        count = 0

        # Skip trailing spaces
        while i >= 0 and s[i] == " ":
            i -= 1

        # Count last word characters
        while i >= 0 and s[i] != " ":
            count += 1
            i -= 1

        return count
