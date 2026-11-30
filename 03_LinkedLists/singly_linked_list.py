class Node:
    def __init__(self,val):
        self.val = val
        self.next = None

class SinglyLinkdedlist:
    def __init__(self):
        self.head = None

    # append() method adds a single element to the end of a list
    def append(self,val):
        new_node  =  Node(val)
        if self.head == None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node


    # traversal() is the process of visiting each element of a data structure one by one in a specific order
    def traversal(self):
        if self.head == None:
            print("Singly linedlist is empty!!")
        else:
            current = self.head
            while current != None:
                print(current.val , end = " ")
                current = current.next

 # course 223: 10
 
sll = SinglyLinkdedlist()
sll.append(10)
sll.append(20)
sll.append(30)
sll.traversal()