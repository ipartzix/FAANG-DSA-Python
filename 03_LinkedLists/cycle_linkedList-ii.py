# https://leetcode.com/problems/linked-list-cycle-ii/description/
# 142. Linked List Cycle II
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None


class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        slow_p = head
        fast_p = head
        while fast_p != None and fast_p.next != None:
            slow_p = slow_p.next
            fast_p = fast_p.next.next

            if slow_p == fast_p:
                slow_p = head
                while slow_p != fast_p:
                    slow_p = slow_p.next
                    fast_p = fast_p.next
                return slow_p
        return None
