'''
4. Implement insertion at the head and tail of a linked list. 
○ Write Python functions to add a node at the beginning and at the end of a 
singly linked list.
'''
# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Linked list class
class LinkedList:
    def __init__(self):
        self.head = None

    # Insert at the head
    def insert_head(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # Insert at the tail
    def insert_tail(self, data):
        new_node = Node(data)
        if not self.head:  # If list is empty
            self.head = new_node
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = new_node

    # Print linked list
    def print_list(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

# Example usage
ll = LinkedList()
ll.insert_head(20)
ll.insert_head(10)
ll.insert_tail(30)
ll.insert_tail(40)

ll.print_list()