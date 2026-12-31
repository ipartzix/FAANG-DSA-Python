# leetcode : https://leetcode.com/problems/contains-duplicate/
# 217. Contains Duplicate

#dictionary 
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        n = len(nums)
        h_map ={}
        for i in nums:
            if i in h_map:
                h_map[i] = h_map[i] + 1
            else:
                h_map[i] = 1
        for i in h_map:
            if h_map[i] >= 2:
                return True
        return False

# set
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen = set()

        for i in nums:
            if i in seen:
                return True
            seen.add(i)

        return False