from __future__ import annotations
from dataclasses import dataclass
import pytest
from source_module import Node, make_symmetric_tree, make_asymmetric_tree, is_symmetric_tree, is_mirror

def test_make_symmetric_tree_structure():
    """Tests if make_symmetric_tree returns a tree with the expected structure and data."""
    tree = make_symmetric_tree()
    assert tree.data == 1
    assert tree.left.data == 2
    assert tree.right.data == 2
    assert tree.left.left.data == 3
    assert tree.left.right.data == 4
    assert tree.right.left.data == 4
    assert tree.right.right.data == 3

def test_make_asymmetric_tree_structure():
    """Tests if make_asymmetric_tree returns a tree with the expected structure and data."""
    tree = make_asymmetric_tree()
    assert tree.data == 1
    assert tree.left.data == 2
    assert tree.right.data == 2
    assert tree.left.left.data == 3
    assert tree.left.right.data == 4
    assert tree.right.left.data == 3
    assert tree.right.right.data == 4

def test_is_symmetric_tree_on_symmetric_tree():
    """Tests is_symmetric_tree returns True for a known symmetric tree."""
    symmetric_tree = make_symmetric_tree()
    assert is_symmetric_tree(symmetric_tree) is True

def test_is_symmetric_tree_on_asymmetric_tree():
    """Tests is_symmetric_tree returns False for a known asymmetric tree."""
    asymmetric_tree = make_asymmetric_tree()
    assert is_symmetric_tree(asymmetric_tree) is False

def test_is_symmetric_tree_on_empty_tree():
    """Tests is_symmetric_tree returns True for an empty tree (None root)."""
    assert is_symmetric_tree(None) is True

def test_is_mirror_on_symmetric_subtrees():
    """Tests is_mirror returns True for the left and right subtrees of a symmetric tree."""
    tree = make_symmetric_tree()
    # Based on documentation: is_mirror(tree1.left, tree1.right) == True
    assert is_mirror(tree.left, tree.right) is True

def test_is_mirror_on_asymmetric_subtrees():
    """Tests is_mirror returns False for the left and right subtrees of an asymmetric tree."""
    tree = make_asymmetric_tree()
    # Based on documentation: is_mirror(tree2.left, tree2.right) == False
    assert is_mirror(tree.left, tree.right) is False

def test_is_mirror_on_empty_nodes():
    """Tests is_mirror returns True when both nodes are None (base case)."""
    assert is_mirror(None, None) is True

def test_is_mirror_one_side_empty():
    """Tests is_mirror returns False when one side is None and the other is not."""
    # Left is None, Right is a node
    node = Node(10)
    assert is_mirror(None, node) is False
    # Left is a node, Right is None
    assert is_mirror(node, None) is False