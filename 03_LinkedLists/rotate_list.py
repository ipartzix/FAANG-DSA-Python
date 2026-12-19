# leetcode : https://leetcode.com/problems/rotate-list/description/
# 61. Rotate List

# # Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if not head or not head.next:
            return head

        tail = head
        l = 1

        while tail.next:
            tail = tail.next
            l += 1

        # Make the list circular
        tail.next = head

        # Find the new tail
        steps = l - (k % l)

        for _ in range(steps):
            tail = tail.next

        # Break the circle
        head = tail.next
        tail.next = None

        return head