# Leetcode : https://leetcode.com/problems/linked-list-cycle/description/
# 141. Linked List Cycle

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

# broutforce 
class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        temp = head
        my_set = set()
        while temp != None:
            if temp in my_set:
                return True
            else:
                my_set.add(temp)
                temp = temp.next
        return False

# optimal
