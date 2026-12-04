
class HashTable:
    def __init__(self, capacity=10):
        self.capacity = capacity
        self.size = 0
        self.buckets = [[] for _ in range(capacity)]

    # Generate an index for a given key
    def _hash(self, key):
        return hash(key) % self.capacity

    # Insert a new key-value pair or update an existing key
    def insert(self, key, value):
        index = self._hash(key)
        bucket = self.buckets[index]

        for i, (existing_key, existing_value) in enumerate(bucket):
            if existing_key == key:
                bucket[i] = (key, value)
                return

        bucket.append((key, value))
        self.size += 1

        # Resize when load factor exceeds 0.75
        if self.load_factor() > 0.75:
            self._resize()

    # Search for a key
    def search(self, key):
        index = self._hash(key)
        bucket = self.buckets[index]

        for existing_key, value in bucket:
            if existing_key == key:
                return value

        return None

    # Update an existing key
    def update(self, key, new_value):
        index = self._hash(key)
        bucket = self.buckets[index]

        for i, (existing_key, value) in enumerate(bucket):
            if existing_key == key:
                bucket[i] = (key, new_value)
                return True

        return False

    # Delete a key-value pair
    def delete(self, key):
        index = self._hash(key)
        bucket = self.buckets[index]

        for i, (existing_key, value) in enumerate(bucket):
            if existing_key == key:
                bucket.pop(i)
                self.size -= 1
                return True

        return False

    # Calculate load factor
    def load_factor(self):
        return self.size / self.capacity

    # Resize the table and reinsert existing entries
    def _resize(self):
        old_buckets = self.buckets

        self.capacity *= 2
        self.size = 0
        self.buckets = [[] for _ in range(self.capacity)]

        for bucket in old_buckets:
            for key, value in bucket:
                self.insert(key, value)

    # Display the hash table
    def display(self):
        for index, bucket in enumerate(self.buckets):
            print(f"Bucket {index}: {bucket}")

    # Return all stored values
    def values(self):
        result = []

        for bucket in self.buckets:
            for key, value in bucket:
                result.append(value)

        return result
    # Return all stored values
    def values(self):
        result = []

        for bucket in self.buckets:
            for key, value in bucket:
                result.append(value)

        return result   