import unittest
from binary_search_tree import BinarySearchTree


class TestBST(unittest.TestCase):
    def test_insert_search(self):
        bst = BinarySearchTree()
        bst.insert(5)
        bst.insert(3)
        bst.insert(7)
        self.assertTrue(bst.search(3))
        self.assertFalse(bst.search(10))

    def test_delete(self):
        bst = BinarySearchTree()
        for v in [5, 3, 7, 2, 4]:
            bst.insert(v)
        bst.delete(3)
        self.assertFalse(bst.search(3))


if __name__ == "__main__":
    unittest.main()
