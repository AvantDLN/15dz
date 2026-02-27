from bst import BinarySearchTree

if __name__ == "__main__":
    bst = BinarySearchTree()

    bst.insert(50, "A")
    bst.insert(30, "B")
    bst.insert(70, "C")
    bst.insert(20, "D")
    bst.insert(40, "E")
    bst.insert(60, "F")
    bst.insert(80, "G")

    print("Элементы дерева (inorder):", bst.inorder())
    print("Высота дерева:", bst.height())
    print("Сбалансировано:", bst.is_balanced())

    print("Поиск ключа 40:", bst.search(40))
    print("Поиск ключа 90:", bst.search(90))

    bst.delete(70)
    print("После удаления ключа 70:", bst.inorder())
    print("Высота дерева:", bst.height())
    print("Сбалансировано:", bst.is_balanced())