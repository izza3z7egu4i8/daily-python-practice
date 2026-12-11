"""Day 11: Binary search tree (BST).

A binary search tree keeps values ordered: every value in the left
subtree is smaller than the node's value, and every value in the
right subtree is larger. That makes search, insert, and in-order
traversal (which yields values in sorted order) straightforward.
"""


class Node:
    """One node of the tree."""

    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    """A small binary search tree with insert, search, and traversal."""

    def __init__(self):
        self.root = None

    def insert(self, value):
        """Insert value; duplicates are ignored."""
        if self.root is None:
            self.root = Node(value)
            return
        node = self.root
        while True:
            if value < node.value:
                if node.left is None:
                    node.left = Node(value)
                    return
                node = node.left
            elif value > node.value:
                if node.right is None:
                    node.right = Node(value)
                    return
                node = node.right
            else:
                return  # already present

    def search(self, value):
        """Return True if value is in the tree."""
        node = self.root
        while node is not None:
            if value == node.value:
                return True
            node = node.left if value < node.value else node.right
        return False

    def inorder(self):
        """Return all values in sorted order (left, node, right)."""
        result = []

        def walk(node):
            if node is None:
                return
            walk(node.left)
            result.append(node.value)
            walk(node.right)

        walk(self.root)
        return result

    def height(self):
        """Return the height of the tree (empty tree: 0, one node: 1)."""

        def depth(node):
            if node is None:
                return 0
            return 1 + max(depth(node.left), depth(node.right))

        return depth(self.root)


def main():
    tree = BinarySearchTree()
    for value in [8, 3, 10, 1, 6, 14, 4, 7, 13]:
        tree.insert(value)
    print("inorder:", tree.inorder())
    print("search 6:", tree.search(6))
    print("search 5:", tree.search(5))
    print("height:", tree.height())


if __name__ == "__main__":
    # Self-tests
    empty = BinarySearchTree()
    assert empty.inorder() == []
    assert empty.search(1) is False
    assert empty.height() == 0

    tree = BinarySearchTree()
    for value in [8, 3, 10, 1, 6, 14, 4, 7, 13]:
        tree.insert(value)
    assert tree.inorder() == [1, 3, 4, 6, 7, 8, 10, 13, 14]
    assert tree.search(8) is True
    assert tree.search(1) is True
    assert tree.search(14) is True
    assert tree.search(5) is False
    assert tree.search(0) is False
    assert tree.height() == 4

    # Duplicates are ignored
    tree.insert(6)
    assert tree.inorder() == [1, 3, 4, 6, 7, 8, 10, 13, 14]

    # Inserting in sorted order degenerates into a chain
    chain = BinarySearchTree()
    for value in [1, 2, 3, 4]:
        chain.insert(value)
    assert chain.inorder() == [1, 2, 3, 4]
    assert chain.height() == 4

    print("All tests passed.")
    main()
