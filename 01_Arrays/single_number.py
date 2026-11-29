# leetcode : https://leetcode.com/problems/single-number/description/
# 136. Single Number

# using Dictionary


class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        n = len(nums)
        num_map = {}
        for i in range(n):
            num_map[nums[i]] = num_map.get(nums[i], 0) + 1

        for num in num_map:
            if num_map[num] == 1:
                return num
        return -1


# Using XOR


class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        result = 0

        for num in nums:
            result ^= num

        return result