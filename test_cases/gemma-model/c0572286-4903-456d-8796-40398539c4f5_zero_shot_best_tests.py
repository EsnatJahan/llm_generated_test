from collections import defaultdict
import pytest
from source_module import RandomListNode, copy_random_pointer_v1, copy_random_pointer_v2

@pytest.fixture
def setup_list1():
    """Fixture to set up a simple linked list for testing."""
    # List: 1 -> 2 -> 3
    node1 = RandomListNode(1)
    node2 = RandomListNode(2)
    node3 = RandomListNode(3)

    node1.next = node2
    node2.next = node3
    
    # Set random pointers (e.g., 1.random -> 3, 2.random -> None, 3.random -> 1)
    node1.random = node3
    node2.random = None
    node3.random = node1
    
    return node1

@pytest.fixture
def setup_list2_single():
    """Fixture to set up a single node list."""
    node1 = RandomListNode(10)
    node1.next = None
    node1.random = None
    return node1

@pytest.fixture
def setup_list3_complex():
    """Fixture to set up a more complex list structure."""
    # List: A(1) -> B(2) -> C(3)
    node_a = RandomListNode('A')
    node_b = RandomListNode('B')
    node_c = RandomListNode('C')

    node_a.next = node_b
    node_b.next = node_c
    
    # Set random pointers:
    # A.random -> C
    # B.random -> A
    # C.random -> B
    node_a.random = node_c
    node_b.random = node_a
    node_c.random = node_b
    
    return node_a

def test_random_listnode_init():
    """Test the __init__ method of RandomListNode."""
    node = RandomListNode("test_label")
    assert node.label == "test_label"
    assert node.next is None
    assert node.random is None

def test_copy_random_pointer_v1_simple_list(setup_list1):
    """Test copy_random_pointer_v1 with a simple linear list and random pointers."""
    head = setup_list1
    copied_head = copy_random_pointer_v1(head)

    assert copied_head is not None
    assert copied_head.label == 1
    
    # Check next pointers
    copied_head.next.label == 2
    copied_head.next.next.label == 3
    
    # Check random pointers (based on setup_list1: 1.random -> 3, 3.random -> 1)
    # In the copy, copied_head (1) should point to copied_node_3 (which is copied_head.next.next)
    assert copied_head.random.label == 3
    # In the copy, copied_node_3 (which is copied_head.next.next) should point to copied_head (which is copied_head)
    assert copied_head.next.next.random.label == 1

def test_copy_random_pointer_v1_single_node(setup_list2_single):
    """Test copy_random_pointer_v1 with a single node list."""
    head = setup_list2_single
    copied_head = copy_random_pointer_v1(head)

    assert copied_head is not None
    assert copied_head.label == 10
    assert copied_head.next is None
    assert copied_head.random is None

def test_copy_random_pointer_v1_complex_list(setup_list3_complex):
    """Test copy_random_pointer_v1 with a complex list structure."""
    head = setup_list3_complex
    copied_head = copy_random_pointer_v1(head)

    assert copied_head is not None
    assert copied_head.label == 'A'
    
    # Check next pointers
    copied_head.next.label == 'B'
    copied_head.next.next.label == 'C'
    
    # Check random pointers (A.random -> C, B.random -> A, C.random -> B)
    # A (copied_head) should point to C (copied_head.next.next)
    assert copied

# --- New tests from Iteration 2 ---
from collections import defaultdict
import pytest
from unittest.mock import MagicMock
from source_module import RandomListNode, copy_random_pointer_v1, copy_random_pointer_v2

# Helper function to create a simple linked list for testing
def create_simple_list(labels):
    """Creates a simple linked list from a list of labels."""
    if not labels:
        return None
    nodes = [RandomListNode(label) for label in labels]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i+1]
    return nodes[0]

# FIX: Test case to cover the complex list scenario that previously failed.
# This test ensures that the deep copy logic correctly handles complex 'next' and 'random' pointers.
def test_copy_random_pointer_v1_complex_list():
    """Tests copy_random_pointer_v1 with a list containing complex random pointers."""
    # Setup: Create a list: A -> B -> C
    # A.next = B, A.random = C
    # B.next = C, B.random = A
    # C.next = None, C.random = B
    
    node_a = RandomListNode("A")
    node_b = RandomListNode("B")
    node_c = RandomListNode("C")

    node_a.next = node_b
    node_b.next = node_c
    
    node_a.random = node_c
    node_b.random = node_a
    node_c.random = node_b

    head = node_a
    
    # Expected structure:
    # Copy A -> Copy B -> Copy C
    # Copy A.next = Copy B
    # Copy A.random = Copy C
    # Copy B.next = Copy C
    # Copy B.random = Copy A
    # Copy C.next = None
    # Copy C.random = Copy B
    
    copied_head = copy_random_pointer_v1(head)

    # Verification checks
    assert copied_head is not None
    
    # Check labels
    assert copied_head.label == "A"
    assert copied_head.next.label == "B"
    assert copied_head.next.next.label == "C"

    # Check next pointers
    assert copied_head.next.next.next is None

    # Check random pointers (Crucial for deep copy verification)
    # Copy A.random should point to Copy C
    assert copied_head.random is copied_head.next.next
    
    # Copy B.random should point to Copy A
    assert copied_head.next.random is copied_head
    
    # Copy C.random should point to Copy B
    assert copied_head.next.next.random is copied_head.next

# FIX: Test case to explicitly cover the logic within the second loop of copy_random_pointer_v1.
# This ensures that the assignment of .next and .random pointers for all nodes is correctly handled.
def test_copy_random_pointer_v1_single_node():
    """Tests copy_random_pointer_v1 with a single node list."""
    # Setup: List A
    node_a = RandomListNode("A")
    head = node_a
    node_a.next = None
    node_a.random = None
    
    copied_head = copy_random_pointer_v1(head)
    
    assert copied_head is not None
    assert copied_head.label == "A"
    assert copied_head.next is None
    assert copied_head.random is None

# FIX: Test case to ensure copy_random_pointer_v2 handles the None case correctly,
# specifically testing the initialization of the defaultdict and the handling of None pointers.
def test_copy_random_pointer_v2_with_none_pointers():
    """Tests copy_random_pointer_v2 with a list containing None pointers."""
    # Setup: List A -> None
    node_a = RandomListNode("A")
    node_a.next = None
    node_a.random = None
    head = node_a
    
    copied_head = copy_random_pointer_v2(head)
    
    assert copied_head is not None
    assert copied_head.label == "A"
    assert copied_head.next is None
    assert copied_head.random is None

# FIX: Test case to