
class CircularQueue:
    def __init__(self, capacity=100):
        self.capacity = capacity
        self.queue = [None] * capacity
        self.front = 0
        self.rear = -1
        self.size = 0

    def enqueue(self, data):
        if self.is_full():
            return False

        self.rear = (self.rear + 1) % self.capacity
        self.queue[self.rear] = data
        self.size += 1

        return True

    def dequeue(self):
        if self.is_empty():
            return None

        removed_data = self.queue[self.front]
        self.queue[self.front] = None

        self.front = (self.front + 1) % self.capacity
        self.size -= 1

        if self.size == 0:
            self.front = 0
            self.rear = -1

        return removed_data

    def peek(self):
        if self.is_empty():
            return None

        return self.queue[self.front]

    def is_empty(self):
        return self.size == 0

    def is_full(self):
        return self.size == self.capacity

    def get_size(self):
        return self.size

    def display(self):
        elements = []

        for i in range(self.size):
            index = (self.front + i) % self.capacity
            elements.append(self.queue[index])

        return elements
