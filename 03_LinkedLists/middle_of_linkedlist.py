# Leetcode : https://leetcode.com/problems/middle-of-the-linked-list/description/
# 876. Middle of the Linked List

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# broutforce

class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        n = 0
        temp = head

        # Count the number of nodes
        while temp is not None:
            n += 1
            temp = temp.next

        # Move to the middle node
        temp = head
        for i in range(n // 2):
            temp = temp.next

        return temp

# optimal
# TortoiseHare Approch


class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:

        slow_pointer = head
        fast_pointer = head
        while fast_pointer is not None and fast_pointer.next is not None:
            slow_pointer = slow_pointer.next
            fast_pointer = fast_pointer.next.next
        return slow_pointer
