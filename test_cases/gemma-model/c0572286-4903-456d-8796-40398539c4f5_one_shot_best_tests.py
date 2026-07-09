from collections import defaultdict
import pytest
from source_module import RandomListNode, copy_random_pointer_v1, copy_random_pointer_v2

@pytest.fixture
def setup_list():
    """Fixture to create a simple linked list for testing."""
    # Create nodes: 1 -> 2 -> 3
    node1 = RandomListNode(1)
    node2 = RandomListNode(2)
    node3 = RandomListNode(3)

    node1.next = node2
    node2.next = node3
    
    # Set random pointers for testing
    node1.random = node3  # 1 -> random points to 3
    node2.random = node1  # 2 -> random points to 1
    node3.random = node2  # 3 -> random points to 2

    return node1

def test_random_list_structure(setup_list):
    """Test that the setup list is correctly constructed."""
    head = setup_list
    assert head is not None
    assert head.label == 1
    assert head.next is setup_list.next
    assert head.random is setup_list.random

def test_copy_random_pointer_v1_simple_list(setup_list):
    """Test copy_random_pointer_v1 on a simple list structure."""
    original_head = setup_list
    copied_head = copy_random_pointer_v1(original_head)

    assert copied_head is not None
    assert copied_head.label == 1
    
    # Check next pointers
    copied_head.next.label == 2
    copied_head.next.next.label == 3
    
    # Check random pointers (must point to the correct copied nodes)
    # Original: 1.random -> 3. Copied: 1.random -> 3_copy
    assert copied_head.random is copied_head.next.next
    # Original: 2.random -> 1. Copied: 2.random -> 1_copy
    assert copied_head.next.random is copied_head
    # Original: 3.random -> 2. Copied: 3.random -> 2_copy
    assert copied_head.next.next.random is copied_head.next

def test_copy_random_pointer_v1_single_node():
    """Test copy_random_pointer_v1 with a single node list."""
    node1 = RandomListNode(10)
    node1.next = None
    node1.random = None
    
    copied_head = copy_random_pointer_v1(node1)
    
    assert copied_head is not None
    assert copied_head.label == 10
    assert copied_head.next is None
    assert copied_head.random is None

def test_copy_random_pointer_v1_empty_list():
    """Test copy_random_pointer_v1 with a None head (empty list)."""
    copied_head = copy_random_pointer_v1(None)
    assert copied_head is None

def test_copy_random_pointer_v2_simple_list(setup_list):
    """Test copy_random_pointer_v2 on a simple list structure."""
    original_head = setup_list
    copied_head = copy_random_pointer_v2(original_head)

    assert copied_head is not None
    assert copied_head.label == 1
    
    # Check next pointers
    copied_head.next.label == 2
    copied_head.next.next.label == 3
    
    # Check random pointers (must point to the correct copied nodes)
    # Original: 1.random -> 3. Copied: 1.random -> 3_copy
    assert copied_head.random is copied_head.next.next
    # Original: 2.random -> 1. Copied: 2.random -> 1_copy
    assert copied_head.next.random is copied_head
    # Original: 3.random -> 2. Copied: 3.random -> 2_copy
    assert copied_head.next.next.random is copied_head.next

def test_copy_random_pointer_v2_single_node():
    """Test copy_random_pointer_v2 with a single node list."""
    node1 = RandomListNode(10)
    node1.next