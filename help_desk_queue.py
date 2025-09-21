# Import the Node class you created in node.py
from node import Node
from typing import Any, Optional

# Implement your Queue class here
# A queue is a FIFO (first in, first out) data structure.  When you add an item to the queue, it goes to the end.
class Queue:
    def __init__(self):
        self.front: Optional[Node] = None
        self.rear: Optional[Node] = None

# Add a new node with the given value to the rear of the queue
    def enqueue(self, value):
        new_node = Node(value)
        if self.rear is None:  # Queue is empty.  Initialize front and rear.
            self.front = new_node
            self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node

# Return the value of the node at the front of the queue and remove it
    def dequeue(self):
        if self.front is None:
            # queue is empty which is an error condition
            # raise causes an exception.  The IndexError is a built-in exception type for invalid index ops
            raise IndexError("Dequeue from empty queue")
        
        value = self.front.value
        self.front = self.front.next

        # If queue becomes empty, rear should also be None
        if self.front is None:
            self.rear = None

        return value

# Return the value of the node at the front of the queue without removing it
    def peek(self):
        if self.front is None:
            # queue is empty which is an error condition
            # raise causes an exception.  The IndexError is a built-in exception type for invalid index ops
            raise IndexError("Peek from empty queue")
        return self.front.value

# Print all of the nodes in the queue from front to rear
    def print_queue(self):
        current = self.front
        if current is None:
            print("No customers in the queue.")
            return
        while current:
            print(current.value, end="")
            current = current.next
            if current is not None:
                print(" -> ", end="")
        print()

# the main execution routine for the help desk ticketing system
def run_help_desk():
    # Create an instance of the Queue class
    ticket_queue = Queue()

    while True:
        print("\n--- Help Desk Ticketing System ---")
        print("1. Add customer")
        print("2. Help next customer")
        print("3. View next customer")
        print("4. View all waiting customers")
        print("5. Exit")
        choice = input("Select an option: ")

        if choice == "1":
            # Add a new customer to the queue with their name
            name = input("Enter customer name: ")
            ticket_queue.enqueue(name)
            print(f"{name} added to the queue.")
        elif choice == "2":
            # Help the next customer in the queue and return message that they were helped
            if ticket_queue.front is not None:
                helped_customer = ticket_queue.dequeue()
                print(f"Helping customer: {helped_customer}")
            else:
                print("No customers in the queue.")
        elif choice == "3":
            # Peek at the next customer in the queue and return their name
            if ticket_queue.front is not None:
                next_customer = ticket_queue.peek()
                print(f"Next customer: {next_customer}")
            else:
                print("No customers in the queue.")
        elif choice == "4":
            # Print all customers in the queue
            print("\nWaiting customers:")
            ticket_queue.print_queue()
        elif choice == "5":
            print("Exiting Help Desk System.")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    run_help_desk()
