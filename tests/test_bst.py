from bst import BinarySearchTree

def test_insert_search():
    bst = BinarySearchTree()
    bst.insert(10, "A")
    bst.insert(5, "B")
    bst.insert(15, "C")
    assert bst.search(10) == "A"
    assert bst.search(5) == "B"
    assert bst.search(15) == "C"
    assert bst.search(20) is None