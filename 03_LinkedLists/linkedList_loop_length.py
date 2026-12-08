# Length of Loop in LL
def loopLinkedList(head: int | None) -> None :
    slow = head
    fast = head
    while fast != None and fast.next != None:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            slow = slow.next 
            count = 1
            while slow != fast:
                slow = slow.next
                count += 1
            return count
    return 0