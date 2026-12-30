# leetcode: https://leetcode.com/problems/kth-distinct-string-in-an-array
# 2053. Kth Distinct String in an Array
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        n = len(arr)
        counter = k
        h_map = {}
        for i in arr:
            if i in h_map:
                h_map[i] += 1
            else:
                h_map[i] = 1
        for i in h_map :
            if h_map[i] == 1:
                counter -=1
                if counter == 0 :
                    return i
        return ""