# Leetcode : https://leetcode.com/problems/reverse-linked-list/description/
# 206. Reverse Linked List

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        temp = head
        prev = None
        while temp != None:
            front = temp.next
            temp.next = prev
            prev = temp
            temp = front
        return prev