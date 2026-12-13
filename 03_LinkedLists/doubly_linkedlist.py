
# =====================================================
# DOUBLY LINKED LIST IMPLEMENTATION
# =====================================================
# Each node contains:
# 1. val  -> Stores the data
# 2. next -> Points to the next node
# 3. prev -> Points to the previous node
#
# Example:
# None <- 10 <-> 20 <-> 30 -> None
# =====================================================


class DoublyLL:

    # =================================================
    # CONSTRUCTOR
    # =================================================
    # Initializes a new node and manages the head.
    #
    # If a value is provided, the node becomes the head.
    # Otherwise, the linked list starts empty.
    # =================================================

    def __init__(self, val=None):

        self.val = val       # Store node data
        self.next = None     # Initially, no next node
        self.prev = None     # Initially, no previous node

        # If value exists, this node becomes the head
        self.head = self if val is not None else None


    # =================================================
    # 1. INSERT AT HEAD
    # =================================================
    # Adds a new node at the beginning of the list.
    #
    # Before: 10 <-> 20 <-> 30
    # Insert:  5
    # After:   5 <-> 10 <-> 20 <-> 30
    # =================================================

    def insert_at_head(self, val):

        # Create a new node
        new_node = DoublyLL(val)

        # Case 1: If the list is empty
        if not self.head:

            # Make the new node the head
            self.head = new_node

        else:

            # Connect the new node to the current head
            new_node.next = self.head

            # Connect the old head back to the new node
            self.head.prev = new_node

            # Update head to the new node
            self.head = new_node


    # =================================================
    # 2. APPEND (INSERT AT END)
    # =================================================
    # Adds a new node at the end of the linked list.
    #
    # Before: 10 <-> 20 <-> 30
    # Append: 40
    # After:  10 <-> 20 <-> 30 <-> 40
    # =================================================

    def append(self, val):

        # Create a new node
        new_node = DoublyLL(val)

        # Case 1: If the list is empty
        if not self.head:

            # Make the new node the head
            self.head = new_node
            return

        # Start traversal from the head
        current = self.head

        # Move forward until the last node
        # The last node has next = None
        while current.next:

            current = current.next

        # Connect the last node to the new node
        current.next = new_node

        # Connect the new node back to the last node
        new_node.prev = current


    # =================================================
    # 3. INSERT AT A GIVEN POSITION
    # =================================================
    # Inserts a new node at a specific index.
    # Position starts from 0.
    #
    # Before: 10 <-> 20 <-> 30
    # Insert 15 at position 1
    # After:  10 <-> 15 <-> 20 <-> 30
    # =================================================

    def insert_at(self, val, position):

        # Negative positions are invalid
        if position < 0:

            print("Invalid position")
            return

        # If position is 0, insert at the head
        if position == 0:

            self.insert_at_head(val)
            return

        # Start traversal from the head
        current = self.head

        # Counter to track the current index
        count = 0

        # Move until we reach the node
        # immediately before the required position
        while current and count < position - 1:

            current = current.next
            count += 1

        # If current becomes None,
        # the requested position is out of bounds
        if current is None:

            print("Position out of bounds")
            return

        # Create a new node
        new_node = DoublyLL(val)

        # Connect the new node to the next node
        new_node.next = current.next

        # Connect the new node to the previous node
        new_node.prev = current

        # If a next node exists,
        # update its previous pointer
        if current.next:

            current.next.prev = new_node

        # Connect the previous node to the new node
        current.next = new_node


    # =================================================
    # 4. TRAVERSE FORWARD
    # =================================================
    # Prints all nodes from head to tail.
    #
    # Direction:
    # Head -> Next -> Next -> Tail
    #
    # Output: 10 20 30 40
    # =================================================

    def traverse_forward(self):

        # Start from the first node
        current = self.head

        # Check whether the list is empty
        if current is None:

            print("List is empty")
            return

        # Continue until the end of the list
        while current:

            # Print the current node's value
            print(current.val, end=" ")

            # Move to the next node
            current = current.next

        # Move to the next line
        print()


    # =================================================
    # 5. TRAVERSE BACKWARD
    # =================================================
    # Prints all nodes from tail to head.
    #
    # First, reach the last node using next.
    # Then, move backward using prev.
    #
    # Output: 40 30 20 10
    # =================================================

    def traverse_backward(self):

        # Start from the head
        current = self.head

        # Check whether the linked list is empty
        if current is None:

            print("List is empty")
            return

        # Step 1: Reach the last node
        while current.next:

            current = current.next

        # Step 2: Traverse backward using prev
        while current:

            # Print the current node's value
            print(current.val, end=" ")

            # Move to the previous node
            current = current.prev

        # Move to the next line
        print()


    # =================================================
    # 6. INSERT AT TAIL
    # =================================================
    # Adds a new node at the end of the linked list.
    #
    # Before: 10 <-> 20 <-> 30
    # Insert: 40
    # After:  10 <-> 20 <-> 30 <-> 40
    #
    # This method reuses append() because both
    # operations perform exactly the same task.
    # =================================================

    def insert_at_tail(self, val):

        # Call append to insert the node at the end
        self.append(val)


# =====================================================
# MAIN PROGRAM: TESTING ALL METHODS
# =====================================================

# Create a linked list with the first node containing 10
dll = DoublyLL(10)

# Append nodes at the end
dll.append(20)
dll.append(30)

# Insert a node at the beginning
dll.insert_at_head(5)

# Insert 15 at index 2
dll.insert_at(15, 2)


# Display the linked list from head to tail
print("Forward Traversal:")
dll.traverse_forward()

# Display the linked list from tail to head
print("Backward Traversal:")
dll.traverse_backward()


# =====================================================
# TESTING INSERT AT TAIL
# =====================================================

# Create another linked list
dll2 = DoublyLL(10)

# Insert nodes at the tail
dll2.insert_at_tail(20)
dll2.insert_at_tail(30)
dll2.insert_at_tail(40)

# Insert a node at the head
dll2.insert_at_head(5)

# Display forward traversal
print("\nForward Traversal:")
dll2.traverse_forward()

# Display backward traversal
print("Backward Traversal:")
dll2.traverse_backward()
