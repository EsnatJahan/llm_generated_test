import unittest
import pytest
from source_module import Node, first_cyclic_node

def create_list_with_cycle(values):
    """Helper function to create a linked list structure with a cycle."""
    if not values:
        return None

    nodes = [Node(val) for val in values]
    
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i+1]
    
    head = nodes[0]
    
    # Create the cycle: last node points to a node earlier in the list
    if len(values) > 1:
        # Example: A -> B -> C -> D -> E -> C (values = ['A', 'B', 'C', 'D', 'E'])
        # The last node (E) points to the node at index 2 (C)
        nodes[-1].next = nodes[2]
    
    return head

def test_first_cyclic_node_simple_case():
    """Tests a simple cycle: 1 -> 2 -> 3 -> 4 -> 5 -> 1. Should return Node(1)."""
    # List: 1 -> 2 -> 3 -> 4 -> 5 -> (points back to 1)
    head = Node(1)
    n2 = Node(2)
    n3 = Node(3)
    n4 = Node(4)
    n5 = Node(5)

    head.next = n2
    n2.next = n3
    n3.next = n4
    n4.next = n5
    n5.next = head  # Cycle back to head (Node(1))

    result_node = first_cyclic_node(head)
    assert result_node is not None
    assert result_node.val == 1

def test_first_cyclic_node_cycle_at_head():
    """Tests a cycle where the cycle starts at the head (e.g., 1 -> 2 -> 1). Should return Node(1)."""
    # List: 1 -> 2 -> 1
    head = Node(1)
    n2 = Node(2)

    head.next = n2
    n2.next = head  # Cycle back to head (Node(1))

    result_node = first_cyclic_node(head)
    assert result_node is not None
    assert result_node.val == 1

def test_first_cyclic_node_cycle_later_in_list():
    """Tests a cycle where the cycle starts later in the list (e.g., 1 -> 2 -> 3 -> 4 -> 2). Should return Node(2)."""
    # List: 1 -> 2 -> 3 -> 4 -> (points back to 2)
    head = Node(1)
    n2 = Node(2)
    n3 = Node(3)
    n4 = Node(4)

    head.next = n2
    n2.next = n3
    n3.next = n4
    n4.next = n2  # Cycle back to n2 (Node(2))

    result_node = first_cyclic_node(head)
    assert result_node is not None
    assert result_node.val == 2

def test_first_cyclic_node_no_cycle():
    """Tests a list that is not cyclic (linear list). Should return None."""
    # List: 1 -> 2 -> 3 -> None
    head = Node(1)
    n2 = Node(2)
    n3 = Node(3)

    head.next = n2
    n2.next = n3
    # n3.next remains None

    result_node = first_cyclic_node(head)
    assert result_node is None

def test_first_cyclic_node_single_node_no_cycle():
    """Tests a single node list with no cycle. Should return None."""
    head = Node(10)
    
    result_node = first_cyclic_node(head)
    assert result_node is None

def test_first_cyclic_node_empty_list():
    """Tests an empty list (None head). Should return None."""
    head = None
    
    result_node = first_cyclic_node(head)
    assert result_node is None

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import MagicMock
from source_module import Node, first_cyclic_node

def create_linked_list_with_cycle(values):
    """Helper function to create a linked list structure for testing."""
    if not values:
        return None

    nodes = [Node(v) for v in values]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i+1]
    
    if len(nodes) > 0:
        # Create a cycle: last node points to the node at index 'cycle_start_index'
        # For simplicity in testing, we will handle cycle creation explicitly in tests
        pass
    
    return nodes[0]

def test_first_cyclic_node_cycle_at_head():
    """
    FIX: This test ensures the algorithm correctly identifies a cycle where the cycle starts at the head node.
    This covers the initial setup where runner and walker start at head.
    """
    # Setup: 1 -> 2 -> 3 -> 1 (Cycle starts at Node 1)
    node1 = Node(1)
    node2 = Node(2)
    node3 = Node(3)

    node1.next = node2
    node2.next = node3
    node3.next = node1  # Cycle

    result = first_cyclic_node(node1)
    assert result is node1
    assert result.val == 1

def test_first_cyclic_node_cycle_later_in_list():
    """
    FIX: This test covers the standard case where the cycle is not at the head,
    similar to the example in the docstring (A -> B -> C -> D -> E -> C).
    """
    # Setup: A(1) -> B(2) -> C(3) -> D(4) -> E(5) -> C(3)
    node_A = Node('A')
    node_B = Node('B')
    node_C = Node('C')
    node_D = Node('D')
    node_E = Node('E')

    node_A.next = node_B
    node_B.next = node_C
    node_C.next = node_D
    node_D.next = node_E
    node_E.next = node_C  # Cycle: E points back to C

    result = first_cyclic_node(node_A)
    assert result is node_C
    assert result.val == 'C'

def test_first_cyclic_node_no_cycle():
    """
    FIX: This test ensures the function returns None when no cycle exists,
    covering the case where runner or runner.next becomes None before a cycle is found.
    """
    # Setup: 1 -> 2 -> 3 -> None
    node1 = Node(1)
    node2 = Node(2)
    node3 = Node(3)

    node1.next = node2
    node2.next = node3
    node3.next = None

    result = first_cyclic_node(node1)
    assert result is None

def test_first_cyclic_node_empty_list():
    """
    FIX: This test covers the edge case of an empty list (head is None).
    """
    head = None
    result = first_cyclic_node(head)
    assert result is None

def test_first_cyclic_node_single_node_no_cycle():
    """
    FIX: This test covers the edge case of a single node list with no cycle.
    """
    # Setup: 1 -> None
    node1 = Node(1)
    node1.next = None

    result = first_cyclic_node(node1)
    assert result is None

def test_first_cyclic_node_cycle_immediately_after_head():
    """
    FIX: This test specifically targets the scenario where the cycle is formed immediately
    after the first step, ensuring the initial loop logic handles the setup correctly.
    (e.g., 1 -> 1)
    """
    # Setup: 1 -> 1 (Cycle starts at Node 1)
    node1 = Node(1)
    node1.next = node1  # Cycle

    result = first_cyclic_node(node1)
    assert result is node1
    assert result.val == 1