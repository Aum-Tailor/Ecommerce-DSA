
from modules.history import CartHistory

history = CartHistory()

print("TEST 1: Record cart actions")
history.record_action("P1001", 0, 2)
history.record_action("P1001", 2, 5)
history.record_action("P1005", 0, 1)

print("Can undo:", history.can_undo())
print("Can redo:", history.can_redo())

print("\nTEST 2: Undo last action")
action = history.undo()
print("Undone action:", action)
print("Can redo:", history.can_redo())

print("\nTEST 3: Undo another action")
action = history.undo()
print("Undone action:", action)

print("\nTEST 4: Redo an action")
action = history.redo()
print("Redone action:", action)

print("\nTEST 5: New action clears redo history")
history.record_action("P1005", 0, 3)
print("Can redo:", history.can_redo())

print("\nTEST 6: Undo remaining actions")
while history.can_undo():
    print(history.undo())

print("\nTEST 7: Undo when history is empty")
print(history.undo())

print("\nTEST 8: Clear history")
history.record_action("P1002", 0, 1)
history.clear_history()
print("Can undo:", history.can_undo())
print("Can redo:", history.can_redo())
