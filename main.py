from bst import BinarySearchTree

bst = BinarySearchTree()
bst.insert(50, "A")
bst.insert(30, "B")
bst.insert(70, "C")
bst.insert(20, "D")
bst.insert(40, "E")
bst.insert(60, "F")
bst.insert(80, "G")

print("Высота дерева:", bst.height())
print("Сбалансировано?", bst.is_balanced())

print("Поиск 40:", bst.search(40))
print("Поиск 90:", bst.search(90))

bst.delete(20)
print("После удаления 20, поиск 20:", bst.search(20))
