# Create a Node class to represent each customer in the waitlist
class Node:
    def __init__(self,name):
        self.name = name 
        self.next = None
        
    '''
    A class representing a node in a linked list.
    Attributes:
        name (str): The name of the customer.
        next (Node): A reference to the next node in the list.
    '''

# Create a LinkedList class to manage the waitlist
class LinkedList:
    def __init__(self):
        self.head = None
    
    def add_front(self,name):
        new_node = Node(name)
        new_node.next = self.head
        self.head = new_node

    def add_end(self, name):
        new_node = Node(name)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
    
    def remove(self,name):
        current = self.head
        prev = None
        while current:
            if current.name == name:
                if prev:
                    prev.next = current.next
                else:
                    self.head = current.next
                return True  
            prev = current
            current = current.next
        return False
    
    def print_list(self):
        current = self.head
        if not current:
            print("Waitlist is empty.")
            return
        while current:
            print(current.name, end=" -> " if current.next else "\n")
            current = current.next
    '''
    A class representing a linked list to manage a waitlist.
    Attributes:
        head (Node): The first node in the linked list.
    Methods:
        add_front(name): Adds a customer to the front of the waitlist.
        add_end(name): Adds a customer to the end of the waitlist.
        remove(name): Removes a customer from the waitlist by name.
        print_list(): Prints the current waitlist.
    '''
    


def waitlist_generator():
    # Create a new linked list instance
    waitlist =  LinkedList()
    
    while True:
        print("\n--- Waitlist Manager ---")
        print("1. Add customer to front")
        print("2. Add customer to end")
        print("3. Remove customer by name")
        print("4. Print waitlist")
        print("5. Exit")
        
        choice = input("Choose an option (1–5): ")
        
        if choice == "1":
            name = input("Enter customer name to add to front: ")
            # Call the add_front method
            waitlist.add_front(name)
            print(f"{name} has been added to the front of the waitlist")
            

        elif choice == "2":
            name = input("Enter customer name to add to end: ")
            # Call the add_end method
            waitlist.add_end(name)
            print(f"{name} has been added to the end of the waitlist")


        elif choice == "3":
            name = input("Enter customer name to remove: ")
            # Call the remove method
            removed = waitlist.remove(name)
            if removed :
                print(f"{name} has been removed of the waitlist")
            else:
                print(f"{name} has not been found")

        elif choice == "4":
            print("Current waitlist:")
            # Print out the entire linked list using the print_list method.
            waitlist.print_list()
            
            
            

        elif choice == "5":
            print("Exiting waitlist manager.")
            break
        else:
            print("Invalid option. Please choose 1–5.")

# Call the waitlist_generator function to start the program
waitlist_generator()


'''
Design Memo: Write Your Design Memo Include a 200–300 word response in your code or in a .txt file:
- How does your list work?
- What role does the head play?
- When might a real engineer need a custom list like this?
'''

'''
This waitlist program has been created using a custom linked list, a  data structure 
that stores elements in a linear sequence where each element, called a Node, contains data and a 
reference to the next Node.  Each Node in this setup stores the name of a customer at the same time that it contains a pointer
to the next Node in the list. The LinkedList class manages the list as a whole, keeping track of 
the first Node in the list, known as the head.
As the point of entry into the linked list, the head is an important component. The head is the starting
point for all operations, including adding, removing, and printing customers. Adding a customer to the front
involves creating a new Node that points to the current head and then updating the head to this new Node. 
Adding a customer to the end requires traversing the list from the head until reaching the last Node and then linking 
the new Node there.To remove a customer,we need to locate the Node to be removed while
updating references to maintain the list's continuity. Printing the list involves starting at the head and 
following each next pointer until reaching the end.
A real engineer might use a custom linked list when built-in data structures like Python lists do not meet specific
performance or memory requirements.  Linked lists are particularly useful for scenarios where insertions and 
deletions happen frequently, especially at the beginning or middle of the list, because they do not require 
shifting elements like arrays do.  When precise control over the data and its relationships is required, 
queues, stacks, and dynamic memory structures can all be implemented with custom linked lists. 
Additionally, understanding how to implement a linked list helps engineers gain deeper insight into memory 
management, pointers, and algorithm efficiency, which is essential when optimizing complex software systems 
or designing low-level data structures for high-performance applications.
'''