import pytest
from source_module import Node, BTree

@pytest.fixture
def btree_t2():
    """Fixture for a BTree initialized with t=2 (min keys=1, max keys=3)"""
    return BTree(t_val=2)

@pytest.fixture
def btree_t3():
    """Fixture for a BTree initialized with t=3 (min keys=2, max keys=5)"""
    return BTree(t_val=3)

def test_node_initialization():
    """Test that a Node is initialized correctly with empty keys and children."""
    node = Node()
    assert node.keys == []
    assert node.children == []
    assert node.is_leaf is True

def test_node_repr(btree_t2):
    """Test the __repr__ method of Node."""
    node = Node()
    node.keys = [10, 20]
    node.children = [Node(), Node()]
    assert repr(node) == "<id_node: [10, 20]>"

def test_node_is_leaf_property(btree_t2):
    """Test the is_leaf property for a leaf node and an internal node."""
    leaf_node = Node()
    assert leaf_node.is_leaf is True

    internal_node = Node()
    internal_node.children = [Node(), Node()]
    assert internal_node.is_leaf is False

def test_btree_initialization_default_t2():
    """Test BTree initialization with default t_val=2."""
    btree = BTree()
    assert btree.min_numbers_of_keys == 1
    assert btree.max_number_of_keys == 3
    assert btree.root is not None
    assert isinstance(btree.root, Node)

def test_btree_initialization_custom_t3():
    """Test BTree initialization with custom t_val=3."""
    btree = BTree(t_val=3)
    assert btree.min_numbers_of_keys == 2
    assert btree.max_number_of_keys == 5
    assert isinstance(btree.root, Node)

def test_split_child_leaf():
    """Test _split_child when splitting a leaf node (should not happen based on logic, but test structure)."""
    # Note: _split_child logic assumes child is not a leaf if it has children to split.
    # If child is a leaf, child.children is empty.
    btree = BTree(t_val=2) # max_number_of_keys = 3, half_max = 1
    parent = Node()
    parent.keys = [10, 20]
    parent.children = [Node()] # child_index = 0
    
    # To test _split_child, we need a child that can be split, meaning it must have keys > half_max
    child = Node()
    child.keys = [1, 2, 3] # 3 keys, half_max = 1. Keys to move right: [3]
    child.children = [] # It is a leaf
    parent.children[0] = child

    btree._split_child(parent, 0)

    # Expected: parent.keys should be [10, 2] (middle key 2 inserted at index 0)
    # new_right_child keys: [3]
    # child keys: [1]
    # parent children: [Node(keys=[1]), Node(keys=[3])]
    assert parent.keys == [2, 10]
    assert len(parent.children) == 2
    assert parent.children[0].keys == [1]
    assert parent.children[1].keys == [3]
    assert parent.children[1].is_leaf is True

def test_split_child_internal():
    """Test _split_child when splitting an internal node."""
    btree = BTree(t_val=2) # max_number_of_keys = 3, half_max = 1
    parent = Node()
    parent.keys = [100, 50]
    parent.children = [Node(), Node()] # child_index = 1
    
    child = Node()
    child.keys = [1, 2, 3] # 3 keys, half_max = 1