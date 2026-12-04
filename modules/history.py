
from data_structures.stack import Stack


class CartHistory:
    def __init__(self):
        self.undo_stack = Stack()
        self.redo_stack = Stack()

    def record_action(self, product_id, old_quantity, new_quantity):
        action = {
            "product_id": product_id,
            "old_quantity": old_quantity,
            "new_quantity": new_quantity
        }

        self.undo_stack.push(action)

        # A new action makes the previous redo history invalid
        self.redo_stack.clear()

    def undo(self):
        if self.undo_stack.is_empty():
            return None

        action = self.undo_stack.pop()
        self.redo_stack.push(action)

        return action

    def redo(self):
        if self.redo_stack.is_empty():
            return None

        action = self.redo_stack.pop()
        self.undo_stack.push(action)

        return action

    def clear_history(self):
        self.undo_stack.clear()
        self.redo_stack.clear()

    def can_undo(self):
        return not self.undo_stack.is_empty()

    def can_redo(self):
        return not self.redo_stack.is_empty()
