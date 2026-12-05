
from data_structures.circular_queue import CircularQueue

queue = CircularQueue(3)

print("TEST 1: Enqueue")
print(queue.enqueue("A"))
print(queue.enqueue("B"))
print(queue.enqueue("C"))
print(queue.display())

print("\nTEST 2: Queue full")
print(queue.enqueue("D"))
print(queue.is_full())

print("\nTEST 3: Dequeue")
print(queue.dequeue())
print(queue.display())

print("\nTEST 4: Circular insertion")
print(queue.enqueue("D"))
print(queue.display())

print("\nTEST 5: FIFO order")
print(queue.dequeue())
print(queue.dequeue())
print(queue.dequeue())
print(queue.is_empty())
