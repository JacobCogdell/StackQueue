# Import the Node class you created in node.py
from node import Node
from typing import Any, Optional

# Implement your Stack class here
class Stack:
    def __init__(self):
        self.top: Optional[Node] = None

# Push a new value onto the stack
    def push(self, value: Any) -> None:
        new_node = Node(value)
        new_node.set_next(self.top)  # link new node to current top
        self.top = new_node          # update top to the new node

# Return the top value from the stack and remove it
    def pop(self) -> Any:
        if self.top is None:
            # stack is empty which is an error condition
            # raise causes an exception.  The IndexError is a built-in exception type for invalid index ops
            raise IndexError("Pop from empty stack")
        popped_value = self.top.value
        self.top = self.top.get_next()
        return popped_value

# Return the top value from the stack without removing it
    def peek(self) -> Any:
        if self.top is None:
            # stack is empty which is an error condition
            # raise causes an exception.  The IndexError is a built-in exception type for invalid index ops
            raise IndexError("Peek from empty stack")
        return self.top.value

# Clear the Stack of all its elements
    def clear(self) -> None:
        self.top = None

# Print all of the nodes in the stack from top to bottom
    def print_stack(self) -> None:
        current = self.top
        contents = []
        while current:
            contents.append(str(current.value))
            current = current.get_next()
        print(" -> ".join(contents) if contents else "Stack is empty")



# the main execution routine for the undo/redo manager
def run_undo_redo():
    # Create instances of the Stack class for undo and redo
    undo_stack = Stack()
    redo_stack = Stack()
    

    while True:
        print("\n--- Undo/Redo Manager ---")
        print("1. Perform action")
        print("2. Undo")
        print("3. Redo")
        print("4. View Undo Stack")
        print("5. View Redo Stack")
        print("6. Exit")
        choice = input("Select an option: ")

        if choice == "1":
            action = input("Describe the action (e.g., Insert 'a'): ")
            undo_stack.push(action)
            redo_stack.clear() # Clear the redo stack when a new action is added
            print(f"Action performed: {action}")
        elif choice == "2":
            if undo_stack.peek() is not None:
                action = undo_stack.pop()
                redo_stack.push(action)
                print(f"Action undone: {action}")
            else:
                print("No action to undo.")
        elif choice == "3":
            if redo_stack.peek() is not None:
                action = redo_stack.pop()
                undo_stack.push(action)
                print(f"Action redone: {action}")
            else:
                print("No action to redo.")
        elif choice == "4":
            print("\nUndo Stack:")
            undo_stack.print_stack()
        elif choice == "5":
            print("\nRedo Stack:")
            redo_stack.print_stack()
        elif choice == "6":
            print("Exiting Undo/Redo Manager.")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    run_undo_redo()