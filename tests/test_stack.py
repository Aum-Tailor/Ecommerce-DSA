
from data_structures.stack import Stack

stack = Stack()

print("TEST 1: Push elements")
stack.push("Add P1001")
stack.push("Update P1001")
stack.push("Remove P1005")
print("Stack size:", stack.size())

print("\nTEST 2: Peek top element")
print("Top element:", stack.peek())

print("\nTEST 3: Pop element")
print("Removed:", stack.pop())
print("New top:", stack.peek())

print("\nTEST 4: Check LIFO order")
print(stack.pop())
print(stack.pop())
print("Stack empty:", stack.is_empty())

print("\nTEST 5: Pop from empty stack")
print(stack.pop())

print("\nTEST 6: Clear stack")
stack.push("Add P1002")
stack.push("Update P1002")
stack.clear()
print("Stack size:", stack.size())
print("Stack empty:", stack.is_empty())
