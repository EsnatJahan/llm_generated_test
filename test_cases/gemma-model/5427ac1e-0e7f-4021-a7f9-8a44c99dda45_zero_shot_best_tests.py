import pytest
from source_module import Node, is_cyclic

def test_is_cyclic_empty_list():
    """Test case for an empty linked list (head is None)."""
    head = None
    assert is_cyclic(head) is False

def test_is_cyclic_single_node_no_cycle():
    """Test case for a single node list with no cycle."""
    # List: 1 -> None
    head = Node(1)
    assert is_cyclic(head) is False

def test_is_cyclic_two_nodes_no_cycle():
    """Test case for a two-node list with no cycle."""
    # List: 1 -> 2 -> None
    node1 = Node(1)
    node2 = Node(2)
    node1.next = node2
    assert is_cyclic(node1) is False

def test_is_cyclic_two_nodes_with_cycle():
    """Test case for a two-node list forming a cycle (1 -> 2 -> 1).
    Note: The provided implementation checks for runner == walker, which implies
    it checks for a cycle involving the runner skipping nodes.
    For a simple two-node cycle (1->2->1), runner starts at 1, walker starts at 1.
    Loop 1: runner moves to 1.next.next (which is 1). walker moves to 1.next (which is 2). runner != walker.
    Loop 2: runner moves to 1.next.next (which is 1). walker moves to 2.next (which is 1). runner == walker. Returns True.
    """
    # List: 1 -> 2 -> 1 (Cycle)
    node1 = Node(1)
    node2 = Node(2)
    node1.next = node2
    node2.next = node1  # Cycle created
    assert is_cyclic(node1) is True

def test_is_cyclic_three_nodes_no_cycle():
    """Test case for a three-node list with no cycle."""
    # List: 1 -> 2 -> 3 -> None
    node1 = Node(1)
    node2 = Node(2)
    node3 = Node(3)
    node1.next = node2
    node2.next = node3
    assert is_cyclic(node1) is False

def test_is_cyclic_three_nodes_cycle_at_end():
    """Test case for a three-node list forming a cycle (1 -> 2 -> 3 -> 1)."""
    # List: 1 -> 2 -> 3 -> 1 (Cycle)
    node1 = Node(1)
    node2 = Node(2)
    node3 = Node(3)
    node1.next = node2
    node2.next = node3
    node3.next = node1  # Cycle created
    assert is_cyclic(node1) is True

def test_is_cyclic_long_list_no_cycle():
    """Test case for a longer list with no cycle."""
    # List: 1 -> 2 -> 3 -> 4 -> 5 -> None
    node1 = Node(1)
    node2 = Node(2)
    node3 = Node(3)
    node4 = Node(4)
    node5 = Node(5)
    node1.next = node2
    node2.next = node3
    node3.next = node4
    node4.next = node5
    assert is_cyclic(node1) is False

def test_is_cyclic_long_list_with_cycle_in_middle():
    """Test case for a longer list with a cycle in the middle."""
    # List: 1 -> 2 -> 3 -> 4 -> 2 (Cycle: 2 points back to 2's predecessor's next, or 4 points to 2)
    # Let's construct a cycle: 1 -> 2 -> 3 -> 4 -> 2
    node1 = Node(1)
    node2 = Node(2)
    node3 = Node(3)
    node4 = Node(4)
    node1.next = node2
    node2.next = node3
    node3.next = node4
    node4.next = node2  # Cycle: 4 points back to 2
    assert is_cyclic(node1) is True