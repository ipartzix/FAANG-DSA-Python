# Reverse a Doubly Linked List

class DoublyLL:
    def __init__(self, val):
        self.val = val
        self.prev = None
        self.next = None

    def ReverseDLL(self, head):
        if head is None:
            return None

        curr = head
        temp = None

        while curr:
            temp = curr.prev
            curr.prev = curr.next
            curr.next = temp

            curr = curr.prev

        if temp:
            head = temp.prev

        return head