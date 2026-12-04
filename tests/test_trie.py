
from data_structures.trie import Trie

trie = Trie()

trie.insert("Wireless Headphones", "P1001")
trie.insert("Wireless Mouse", "P1002")
trie.insert("Smart Watch", "P1003")
trie.insert("Smartphone", "P1004")
trie.insert("Watch", "P1005")

print("TEST 1: Prefix search - wire")
print(trie.search_prefix("wire"))

print("\nTEST 2: Prefix search - smart")
print(trie.search_prefix("smart"))

print("\nTEST 3: Case-insensitive search - WIRE")
print(trie.search_prefix("WIRE"))

print("\nTEST 4: Invalid prefix - xyz")
print(trie.search_prefix("xyz"))

print("\nTEST 5: Delete Wireless Mouse")
print(trie.delete("Wireless Mouse", "P1002"))

print("Search after deletion:")
print(trie.search_prefix("wire"))

print("\nTEST 6: Delete non-existing product")
print(trie.delete("Wireless Mouse", "P9999"))
