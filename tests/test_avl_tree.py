
from data_structures.avl_tree import AVLTree

tree = AVLTree()

tree.insert(2499, "P1001")
tree.insert(999, "P1002")
tree.insert(4999, "P1003")
tree.insert(1499, "P1004")
tree.insert(2499, "P1005")

print("TEST 1: Inorder traversal")
print(tree.inorder())

print("\nTEST 2: Search for price 2499")
print(tree.search(2499))

print("\nTEST 3: Search for non-existing price")
print(tree.search(5000))

print("\nTEST 4: Price range 1000 to 3000")
print(tree.range_search(1000, 3000))

print("\nTEST 5: Delete one product at price 2499")
tree.delete(2499, "P1001")
print(tree.search(2499))

print("\nTEST 6: Delete remaining product at price 2499")
tree.delete(2499, "P1005")
print(tree.search(2499))

print("\nTEST 7: Final inorder traversal")
print(tree.inorder())
