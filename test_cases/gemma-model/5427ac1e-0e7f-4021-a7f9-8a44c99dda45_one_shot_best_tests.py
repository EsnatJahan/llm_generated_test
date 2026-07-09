import pytest
from source_module import Node, is_cyclic

def test_is_cyclic_empty_list():
    """Test case for an empty linked list (head is None)."""
    assert is_cyclic(None) is False

def test_is_cyclic_no_cycle_linear_list():
    """Test case for a simple linear linked list (no cycle)."""
    # Setup: 1 -> 2 -> 3 -> None
    node1 = Node(1)
    node2 = Node(2)
    node3 = Node(3)
    node1.next = node2
    node2.next = node3
    assert is_cyclic(node1) is False

def test_is_cyclic_cycle_at_head():
    """Test case where the list points back to the head (cycle)."""
    # Setup: 1 -> 2 -> 1
    node1 = Node(1)
    node2 = Node(2)
    node1.next = node2
    node2.next = node1  # Cycle created
    assert is_cyclic(node1) is True

def test_is_cyclic_cycle_in_middle():
    """Test case where the cycle occurs in the middle of the list."""
    # Setup: 1 -> 2 -> 3 -> 2 (Cycle: 2 -> 3 -> 2)
    node1 = Node(1)
    node2 = Node(2)
    node3 = Node(3)
    node1.next = node2
    node2.next = node3
    node3.next = node2  # Cycle created
    assert is_cyclic(node1) is True

def test_is_cyclic_self_loop_edge_case():
    """Test case for a single node pointing to itself (self-loop)."""
    # Setup: 1 -> 1
    node1 = Node(1)
    node1.next = node1  # Self-loop
    assert is_cyclic(node1) is True

def test_is_cyclic_two_nodes_no_cycle():
    """Test case for two nodes with no cycle."""
    # Setup: 1 -> 2 -> None
    node1 = Node(1)
    node2 = Node(2)
    node1.next = node2
    node2.next = None
    assert is_cyclic(node1) is False

def test_is_cyclic_two_nodes_cycle():
    """Test case for two nodes forming a cycle."""
    # Setup: 1 -> 2 -> 1
    node1 = Node(1)
    node2 = Node(2)
    node1.next = node2
    node2.next = node1  # Cycle created
    assert is_cyclic(node1) is True