import pytest
from source_module import Node, BTree

@pytest.fixture
def btree_t2():
    """Fixture for a BTree initialized with t=2 (min_keys=1, max_keys=3)"""
    return BTree(t_val=2)

@pytest.fixture
def btree_t3():
    """Fixture for a BTree initialized with t=3 (min_keys=2, max_keys=5)"""
    return BTree(t_val=3)

def test_node_initialization():
    """Test that a Node is initialized correctly with empty keys and children."""
    node = Node()
    assert node.keys == []
    assert node.children == []
    assert node.is_leaf is True

def test_node_is_leaf_property():
    """Test the is_leaf property for a leaf node."""
    leaf = Node()
    assert leaf.is_leaf is True
    leaf.children.append(Node())
    assert leaf.is_leaf is False

    leaf_with_children = Node()
    leaf_with_children.children.append(Node())
    assert leaf_with_children.is_leaf is False

def test_btree_initialization_default_t2():
    """Test BTree initialization with default t=2."""
    btree = BTree()
    assert btree.min_numbers_of_keys == 1
    assert btree.max_number_of_keys == 3
    assert btree.root is not None
    assert isinstance(btree.root, Node)
    assert btree.root.keys == []
    assert btree.root.children == []

def test_btree_initialization_custom_t3():
    """Test BTree initialization with custom t=3."""
    btree = BTree(t_val=3)
    assert btree.min_numbers_of_keys == 2
    assert btree.max_number_of_keys == 5
    assert isinstance(btree.root, Node)

def test_insert_to_nonfull_node_leaf():
    """Test insertion into a leaf node when it is not full."""
    btree = BTree(t_val=2) # max_keys = 3
    root = btree.root
    
    # Insert first key
    btree.insert_key(10)
    assert root.keys == [10]
    
    # Insert second key
    btree.insert_key(5)
    assert root.keys == [5, 10] # Insertion logic seems to insert at i+1 where key <= node.keys[i]
    
    # Insert third key (should fill up)
    btree.insert_key(15)
    assert root.keys == [5, 10, 15]

def test_insert_to_nonfull_node_internal_no_split():
    """Test insertion into an internal node where no split is required."""
    btree = BTree(t_val=2) # max_keys = 3
    
    # Setup: Create a root with keys [10] and two children
    root = btree.root
    child1 = Node()
    child2 = Node()
    root.keys.append(10)
    root.children.extend([child1, child2])
    
    # Fill child1 up to max capacity (3 keys)
    child1.keys = [1, 2, 3]
    child1.is_leaf = True
    
    # Insert key 4 (should go into child2 if possible, or trigger split if child2 is full)
    # Since child2 is empty, it should insert into child2
    btree._insert_to_nonfull_node(root, 4)
    
    # Check if 4 ended up in child2 (index 1)
    assert child2.keys == [4]
    assert root.keys == [10]
    assert root.children[0].keys == [1, 2, 3]
    assert root.children[1].keys == [4]


def test_insert_key_triggers_root_split():
    """Test insertion that causes the root to overflow and split."""
    btree = BTree(t_val=2) # max_keys = 3
    root = btree.root
    
    # Fill root to max capacity (3 keys)