'''
3. Traverse a linked list. 
○ Write a Python class for a simple singly linked list node and a function to print 
all elements. 
'''
# Define a Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Function to traverse and print the linked list
def traverse(head):
    current = head
    while current:  # while current is not None
        print(current.data, end=" -> ")
        current = current.next
    print("None")  # End of list

# Create nodes
node1 = Node(10)
node2 = Node(20)
node3 = Node(30)

# Link nodes
node1.next = node2
node2.next = node3

# Traverse and print
traverse(node1)
