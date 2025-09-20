'''
5. Delete an element in a linked list. 
○ Example: Delete node with value 4 from the list 1 -> 2 -> 4 -> 5. 
○ Provide Python code.
'''

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

        #  create linked lists: 1-> 2-> 4-> 5
        head = Node(1)
        head.next = Node(2)
        head.next.next = Node(4)
        head.next.next.next = None(5)

        # function to delete a node by value
        def delete_node(head, key):
            # if head node itself is a key.
            if head and head.data == key:
                return head.next
            curr = curr.next
            while curr and curr.next:
                if curr.next.data == key:
                    curr.next = curr.next.next
                    break
                curr = curr.next
                return head
            
            # function to print linked lists
            def print_lists(node):
                while node:
                    print(node.data end=" ->" if node.next else"")
                    node = node.next
                    print()
                    print("original list:")
                    print(None)
                

                    # delete node with value 4
                    head = delete_node(head,4)
                    print("After Deletiom:")
                    print(head)

                    
                    
                    
                