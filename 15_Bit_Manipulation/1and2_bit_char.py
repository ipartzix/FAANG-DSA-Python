# leetcode : https://leetcode.com/problems/1-bit-and-2-bit-characters/
# 717. 1-bit and 2-bit Characters
# 
class Solution:
    def isOneBitCharacter(self, bits: list[int]) -> bool:
        i = 0
        while i <len(bits)-1:
            if bits[i] == 0:
                i += 1
            else:
                i += 2
        return i == len(bits)-1