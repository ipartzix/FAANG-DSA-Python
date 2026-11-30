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

    # insert() is a built-in list method that adds a single element at a specific index
    def insert(self,val ,position):
        new_node = Node(val)
        if position == 0:
            new_node.next = self.head
            self.head = new_node
        else:
            current = self.head
            prev_node = current
            count = 0
            while current is not None and count < position:
                prev_node = current
                current = current.next
                count += 1
            prev_node.next = new_node
            new_node.next = current

    # delete() use for delete the element 
    def delete(self,val):
        temp = self.head
        if temp.next is not None :
            if temp.val == val:
                self.head = temp.next
                return
            else:
                found = False
                prev = None
                while temp is not None:
                    if temp.val == val:
                        found= True
                        break
                    prev = temp
                    temp = temp.next
                if found:
                    prev.next = temp.next
                    del temp
                    return
                else:
                    print("Node not found")
 
sll = SinglyLinkdedlist()
sll.append(10)
sll.append(20)
sll.append(30)
sll.traversal()