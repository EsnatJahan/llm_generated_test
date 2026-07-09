from __future__ import annotations
from collections.abc import Iterator
from dataclasses import dataclass
import pytest
from source_module import Node, make_tree_seven, make_tree_nine, main

def test_node_iteration():
    """Test the __iter__ method of the Node class to ensure it yields values in pre-order traversal."""
    tree = Node(10, Node(20), Node(30))
    # Expected order: left subtree, root, right subtree
    expected = [20, 10, 30]
    assert list(tree) == expected

def test_node_length():
    """Test the __len__ method of the Node class to ensure it correctly calculates the number of nodes."""
    tree_single = Node(5)
    assert len(tree_single) == 1

    tree_two = Node(1, Node(2))
    assert len(tree_two) == 2

    tree_complex = Node(1, Node(2, Node(3)))
    assert len(tree_complex) == 3

def test_node_mirror_single_node():
    """Test the mirror method on a single-node tree."""
    tree = Node(0)
    mirrored_tree = tree.mirror()
    assert tree is mirrored_tree  # Should return self
    assert list(mirrored_tree) == [0]

def test_node_mirror_simple_case():
    """Test the mirror method on a node with no children."""
    tree = Node(0)
    mirrored_tree = tree.mirror()
    assert list(mirrored_tree) == [0]

def test_node_mirror_complex_case():
    """Test the mirror method on a complex tree structure based on doctest."""
    # tree = Node(1, Node(0), Node(3, Node(2), Node(4, None, Node(5))))
    left_child = Node(0)
    right_child = Node(3, Node(2), Node(4, None, Node(5)))
    root = Node(1, left_child, right_child)

    mirrored_root = root.mirror()

    # Expected tuple from doctest: (5, 4, 3, 2, 1, 0)
    expected_tuple = (5, 4, 3, 2, 1, 0)
    assert tuple(mirrored_root) == expected_tuple

def test_make_tree_seven_length():
    """Test make_tree_seven to ensure it returns a tree with 7 nodes."""
    tree = make_tree_seven()
    assert len(tree) == 7

def test_make_tree_seven_list_traversal():
    """Test make_tree_seven to ensure the list traversal matches the doctest."""
    tree = make_tree_seven()
    # Expected: [4, 2, 5, 1, 6, 3, 7]
    expected = [4, 2, 5, 1, 6, 3, 7]
    assert list(tree) == expected

def test_make_tree_nine_length():
    """Test make_tree_nine to ensure it returns a tree with 9 nodes."""
    tree = make_tree_nine()
    assert len(tree) == 9

def test_make_tree_nine_list_traversal():
    """Test make_tree_nine to ensure the list traversal matches the doctest."""
    tree = make_tree_nine()
    # Expected: [7, 4, 8, 2, 5, 9, 1, 3, 6]
    expected = [7, 4, 8, 2, 5, 9, 1, 3, 6]
    assert list(tree) == expected

def test_main_mirror_nine_tree():
    """Test the main function's behavior by mirroring the tree created by make_tree_nine."""
    tree = make_tree_nine()
    mirrored_tree = tree.mirror()

    # Expected tuple from doctest: (6, 3, 1, 9, 5, 2, 8, 4, 7)
    expected_tuple = (6, 3, 1, 9, 5, 2, 8, 4, 7)
    assert tuple(mirrored_tree) == expected_tuple

# --- New tests from Iteration 2 ---
from __future__ import annotations
from collections.abc import Iterator
from dataclasses import dataclass
import pytest
from unittest.mock import patch
from source_module import Node, make_tree_seven, make_tree_nine

def test_node_mirror_complex_case():
    """
    Test the mirror method on a complex node structure, verifying the doctest behavior.
    This covers the logic for swapping children and recursively mirroring them.
    """
    # Setup: tree = Node(1, Node(0), Node(3, Node(2), Node(4, None, Node(5))))
    left_child = Node(0)
    right_child = Node(3, Node(2), Node(4, None, Node(5)))
    root = Node(1, left_child, right_child)

    # Expected tuple(tree) from doctest: (0, 1, 2, 3, 4, 5)
    # Expected tuple(tree.mirror()): (5, 4, 3, 2, 1, 0)
    expected_mirror_tuple = (5, 4, 3, 2, 1, 0)

    mirrored_root = root.mirror()

    # Verify the root value remains 1
    assert mirrored_root.value == 1

    # Verify the structure of the mirrored tree based on the doctest expectation
    # The structure of the mirrored tree should be:
    # Root(1) -> left=Right_of_original(3), right=Left_of_original(0)
    # Original right child (3) mirrors to (3, Left=2, Right=4)
    # Original left child (0) mirrors to (0)
    # Original right child's right child (5) mirrors to (5)
    # Original right child's left child (4) mirrors to (4)
    # Original left child's left child (2) mirrors to (2)

    # We check the resulting tuple structure as defined in the doctest
    assert tuple(mirrored_root) == (5, 4, 3, 2, 1, 0)


def test_make_tree_seven_list_traversal():
    """
    Test the list traversal of make_tree_seven, verifying the doctest result.
    This ensures the __iter__ method works correctly for the structure defined in make_tree_seven.
    """
    # Based on doctest: list(tree_seven) == [4, 2, 5, 1, 6, 3, 7]
    tree_seven = make_tree_seven()
    expected_list = [4, 2, 5, 1, 6, 3, 7]
    assert list(tree_seven) == expected_list


def test_make_tree_nine_list_traversal():
    """
    Test the list traversal of make_tree_nine, verifying the doctest result.
    This ensures the __iter__ method works correctly for the structure defined in make_tree_nine.
    """
    # Based on doctest: list(tree_nine) == [7, 4, 8, 2, 5, 9, 1, 3, 6]
    tree_nine = make_tree_nine()
    expected_list = [7, 4, 8, 2, 5, 9, 1, 3, 6]
    assert list(tree_nine) == expected_list


def test_make_tree_nine_mirror_tuple():
    """
    Test the mirror method on make_tree_nine, verifying the doctest result for the tuple representation.
    This specifically tests the recursive mirroring logic for a larger tree structure.
    """
    # Based on doctest: tuple(tree.mirror()) == (6, 3, 1, 9, 5, 2, 8, 4, 7)
    tree_nine = make_tree_nine()
    expected_mirror_tuple = (6, 3, 1, 9, 5, 2, 8, 4, 7)
    actual_mirror_tuple = tuple(tree_nine.mirror())
    assert actual_mirror_tuple == expected_mirror_tuple