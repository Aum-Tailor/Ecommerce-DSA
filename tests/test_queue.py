
from data_structures.queue import Queue

queue = Queue()

print("TEST 1: Enqueue")
queue.enqueue("Order 1")
queue.enqueue("Order 2")
queue.enqueue("Order 3")
print(queue.display())

print("\nTEST 2: Peek")
print(queue.peek())

print("\nTEST 3: Dequeue")
print(queue.dequeue())
print(queue.display())

print("\nTEST 4: FIFO order")
print(queue.dequeue())
print(queue.dequeue())

print("\nTEST 5: Empty queue")
print(queue.dequeue())
print(queue.is_empty())
print(queue.get_size())
