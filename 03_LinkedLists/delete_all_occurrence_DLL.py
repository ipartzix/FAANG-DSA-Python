class Solution:
    # Function to delete all occurrences of a key
    def deleteAllOccurOfX(self, head, k):

        temp = head
        previous = None
        new_head = head

        while temp is not None:

            if temp.data == k:

                next_node = temp.next

                # Update previous node
                if previous:
                    previous.next = next_node

                # Update next node
                if next_node: #if next_node is not None:
                    next_node.prev = previous

                # Update head
                if temp == new_head:
                    new_head = next_node

                temp = next_node

            else:
                previous = temp
                temp = temp.next

        return new_head