# Implement your Node class here
from typing import Any, Optional

class Node:
    def __init__(self, value: Any):
        self.value: Any = value
        self.next: Optional["Node"] = None

# Helper method to set the next node
    def set_next(self, next_node: Optional["Node"]) -> None:
        self.next = next_node

# Helper method to get the next node
    def get_next(self) -> Optional["Node"]:
        return self.next

# Helper method to provide a string reprentation of the node
    def __str__(self):
        return f"Node({self.value})"