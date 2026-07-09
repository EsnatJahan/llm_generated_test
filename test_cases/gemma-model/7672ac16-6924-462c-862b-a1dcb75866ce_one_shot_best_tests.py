import pytest
from source_module import BinaryTreeNode, insert, inorder, make_tree

def test_binary_tree_node_initialization():
    """Test the __init__ method of BinaryTreeNode."""
    node = BinaryTreeNode(42)
    assert node.data == 42
    assert node.left_child is None
    assert node.right_child is None

def test_insert_empty_tree():
    """Test inserting a value into an empty tree."""
    initial_node = None
    new_value = 50
    result_node = insert(initial_node, new_value)
    
    # Check if a node was created
    assert result_node is not None
    assert result_node.data == new_value
    assert result_node.left_child is None
    assert result_node.right_child is None

def test_insert_insert_smaller_value():
    """Test inserting a value smaller than the current node's data (left subtree)."""
    # Start with root node 10
    node_a = BinaryTreeNode(10)
    new_value = 5
    result_node = insert(node_a, new_value)
    
    # Check if the original node's left child was updated
    assert node_a.left_child is not None
    assert node_a.left_child.data == 5
    assert node_a.right_child is None

def test_insert_insert_larger_value():
    """Test inserting a value larger than the current node's data (right subtree)."""
    # Start with root node 10
    node_a = BinaryTreeNode(10)
    new_value = 15
    result_node = insert(node_a, new_value)
    
    # Check if the original node's right child was updated
    assert node_a.right_child is not None
    assert node_a.right_child.data == 15
    assert node_a.left_child is None

def test_insert_insert_equal_value_goes_right():
    """Test inserting a value equal to the current node's data (goes to the right subtree based on implementation)."""
    # Based on the implementation: if new_value < node.data go left, else go right.
    # So, equal values go right.
    node_a = BinaryTreeNode(10)
    new_value = 10
    result_node = insert(node_a, new_value)
    
    # Check if the original node's right child was updated
    assert node_a.right_child is not None
    assert node_a.right_child.data == 10
    assert node_a.left_child is None

def test_insert_complex_structure():
    """Test a sequence of insertions to build a small tree structure."""
    # Insert 50
    root = BinaryTreeNode(50)
    # Insert 30 (left of 50)
    root = insert(root, 30)
    # Insert 70 (right of 50)
    root = insert(root, 70)
    # Insert 20 (left of 30)
    root = insert(root, 20)
    # Insert 40 (right of 30)
    root = insert(root, 40)
    
    # Check structure: 50 -> L: 30 (L: 20, R: 40), R: 70
    assert root.data == 50
    assert root.left_child.data == 30
    assert root.right_child.data == 70
    assert root.left_child.left_child.data == 20
    assert root.left_child.right_child.data == 40
    assert root.left_child.left_child.left_child is None
    assert root.left_child.left_child.right_child is None
    assert root.right_child.data == 70
    assert root.right_child.left_child is None
    assert root.right_child.right_child is None

def test_inorder_empty_tree():
    """Test inorder traversal on an empty tree (None root)."""
    result = inorder(None)
    assert result == []

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import MagicMock
from source_module import BinaryTreeNode, insert, inorder, make_tree

def test_insert_empty_tree_returns_new_node():
    """
    FIX: Ensure the base case in insert() correctly creates and returns a new node 
    when the initial node is None. This covers the first branch of insert.
    """
    # Setup: Start with None (empty tree)
    node_a = None
    new_value = 50
    
    # Action
    result_node = insert(node_a, new_value)
    
    # Assertion: Check if a node was created and its data is correct
    assert result_node is not None
    assert result_node.data == new_value
    assert result_node.left_child is None
    assert result_node.right_child is None

def test_insert_insert_smaller_value_goes_left():
    """
    FIX: Test the recursive case where new_value < node.data, ensuring insertion 
    happens in the left subtree. This covers the first conditional branch in insert.
    """
    # Setup: Create a base node
    node_a = BinaryTreeNode(100)
    new_value = 50
    
    # Action
    result_node = insert(node_a, new_value)
    
    # Assertion: Check structure
    assert result_node is node_a
    assert node_a.left_child is not None
    assert node_a.left_child.data == new_value
    assert node_a.right_child is None

def test_insert_insert_larger_value_goes_right():
    """
    FIX: Test the recursive case where new_value >= node.data (specifically >), 
    ensuring insertion happens in the right subtree. This covers the 'else' branch in insert.
    """
    # Setup: Create a base node
    node_a = BinaryTreeNode(100)
    new_value = 150
    
    # Action
    result_node = insert(node_a, new_value)
    
    # Assertion: Check structure
    assert result_node is node_a
    assert node_a.left_child is None
    assert node_a.right_child is not None
    assert node_a.right_child.data == new_value

def test_insert_insert_equal_value_goes_right():
    """
    FIX: Test the boundary condition where new_value == node.data. Based on the source code 
    (new_value < node.data goes left, else goes right), equal values go to the right subtree.
    """
    # Setup: Create a base node
    node_a = BinaryTreeNode(100)
    new_value = 100
    
    # Action
    result_node = insert(node_a, new_value)
    
    # Assertion: Check structure (should go to the right branch)
    assert result_node is node_a
    assert node_a.left_child is None
    assert node_a.right_child is not None
    assert node_a.right_child.data == new_value

def test_inorder_empty_tree():
    """
    FIX: Test the base case for inorder traversal when the root is None, ensuring it returns an empty list.
    This covers the 'else' branch in inorder().
    """
    # Setup: Empty tree
    node = None
    
    # Action
    result = inorder(node)
    
    # Assertion
    assert result == []

def test_inorder_complex_tree_from_make_tree():
    """
    FIX: Verify the inorder traversal result matches the documented expected output 
    for the tree constructed by make_tree(). This covers the recursive logic of inorder().
    """
    # Setup: Build the tree using the provided function
    root = make_tree()
    expected = [6, 10, 14, 15, 20, 25, 60]
    
    # Action
    result = inorder(root)
    
    # Assertion
    assert result == expected