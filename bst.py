from typing import Optional, Any

class TreeNode:
    def __init__(self, key: int, value: Any) -> None:
        self.key: int = key
        self.value: Any = value
        self.left: Optional['TreeNode'] = None
        self.right: Optional['TreeNode'] = None

class BinarySearchTree:
    def __init__(self) -> None:
        self.root: Optional[TreeNode] = None

    def insert(self, key: int, value: Any) -> None:
        def _insert(node: Optional[TreeNode], key: int, value: Any) -> TreeNode:
            if node is None:
                return TreeNode(key, value)
            if key < node.key:
                node.left = _insert(node.left, key, value)
            elif key > node.key:
                node.right = _insert(node.right, key, value)
            else:
                node.value = value
            return node
        self.root = _insert(self.root, key, value)

    def search(self, key: int) -> Optional[Any]:
        node = self.root
        while node:
            if key == node.key:
                return node.value
            elif key < node.key:
                node = node.left
            else:
                node = node.right
        return None

    def delete(self, key: int) -> None:
        def _min_value_node(node: TreeNode) -> TreeNode:
            current = node
            while current.left:
                current = current.left
            return current

        def _delete(node: Optional[TreeNode], key: int) -> Optional[TreeNode]:
            if node is None:
                return None
            if key < node.key:
                node.left = _delete(node.left, key)
            elif key > node.key:
                node.right = _delete(node.right, key)
            else:
                if node.left is None:
                    return node.right
                elif node.right is None:
                    return node.left
                temp = _min_value_node(node.right)
                node.key = temp.key
                node.value = temp.value
                node.right = _delete(node.right, temp.key)
            return node
        self.root = _delete(self.root, key)

    def height(self) -> int:
        def _height(node: Optional[TreeNode]) -> int:
            if node is None:
                return 0
            return 1 + max(_height(node.left), _height(node.right))
        return _height(self.root)

    def is_balanced(self) -> bool:
        def _check(node: Optional[TreeNode]) -> (bool, int):
            if node is None:
                return True, 0
            left_balanced, left_height = _check(node.left)
            right_balanced, right_height = _check(node.right)
            balanced = left_balanced and right_balanced and abs(left_height - right_height) <= 1
            return balanced, 1 + max(left_height, right_height)
        balanced, _ = _check(self.root)
        return balanced

    def inorder(self) -> list:
        result = []
        def _inorder(node: Optional[TreeNode]):
            if node:
                _inorder(node.left)
                result.append((node.key, node.value))
                _inorder(node.right)
        _inorder(self.root)
        return result