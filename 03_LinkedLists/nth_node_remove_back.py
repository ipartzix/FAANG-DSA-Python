# leetcode : https://leetcode.com/problems/remove-nth-node-from-end-of-list/
# 19. Remove Nth Node From End of List


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# multiparse

class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        length = 0
        temp = head
        while temp != None:
            length += 1
            temp = temp.next

        if length == n:
            new_head = head.next
            del head
            return new_head
        else:
            ps = length - n
            temp = head
            count = 1
            while count < ps:
                temp = temp.next
                count += 1
            temp.next = temp.next.next
            del temp
        return head

# single parse


class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        slow = head
        fast = head

        for _ in range(n):
            fast = fast.next
        if fast == None:
            return head.next

        while fast.next != None:
            slow = slow.next
            fast = fast.next
        slow.next = slow.next.next
        return head
