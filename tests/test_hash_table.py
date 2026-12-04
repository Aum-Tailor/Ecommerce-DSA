
from data_structures.hash_table import HashTable

# Create a hash table
products = HashTable()

# Insert products
products.insert("P1001", "Wireless Headphones")
products.insert("P1002", "Smartphone")
products.insert("P1003", "Laptop")

# Display the hash table
print("Initial Hash Table:")
products.display()

# Search
print("\nSearching for P1002:")
print(products.search("P1002"))

# Update
print("\nUpdating P1002:")
products.update("P1002", "Gaming Smartphone")
print(products.search("P1002"))

# Delete
print("\nDeleting P1003:")
print(products.delete("P1003"))

# Search after deletion
print(products.search("P1003"))

# Display final table
print("\nFinal Hash Table:")
products.display()

# Check size and load factor
print("\nTotal entries:", products.size)
print("Load factor:", products.load_factor())

print("\nTesting collisions:")

collision_table = HashTable(capacity=5)

# Find two keys that map to the same bucket
first_key = "P2001"
second_key = "P2002"

while collision_table._hash(first_key) != collision_table._hash(second_key):
    second_key += "X"

collision_table.insert(first_key, "Product A")
collision_table.insert(second_key, "Product B")

collision_table.display()

print("First key:", collision_table.search(first_key))
print("Second key:", collision_table.search(second_key))

print("\nTesting dynamic resizing:")

resize_table = HashTable(capacity=4)

for i in range(1, 5):
    resize_table.insert(f"P{i}", f"Product {i}")

print("Capacity:", resize_table.capacity)
print("Size:", resize_table.size)
print("Load factor:", resize_table.load_factor())

resize_table.display()
