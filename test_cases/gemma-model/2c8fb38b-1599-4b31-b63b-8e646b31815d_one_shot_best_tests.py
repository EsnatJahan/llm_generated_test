import unittest
import pytest
from source_module import Node, first_cyclic_node

def test_first_cyclic_node_simple_cycle():
    """Test finding the cycle start node in a simple 1->2->3->4->5->1 cycle."""
    # Setup: 1 -> 2 -> 3 -> 4 -> 5 -> 1
    node1 = Node(1)
    node2 = Node(2)
    node3 = Node(3)
    node4 = Node(4)
    node5 = Node(5)

    node1.next = node2
    node2.next = node3
    node3.next = node4
    node4.next = node5
    node5.next = node1  # Cycle back to node1

    result_node = first_cyclic_node(node1)
    assert result_node is not None
    assert result_node.val == 1

def test_first_cyclic_node_cycle_at_head():
    """Test case where the cycle starts at the head node."""
    # Setup: 1 -> 2 -> 1 (Cycle starts at 1)
    node1 = Node(1)
    node2 = Node(2)

    node1.next = node2
    node2.next = node1  # Cycle back to node1

    result_node = first_cyclic_node(node1)
    assert result_node is not None
    assert result_node.val == 1

def test_first_cyclic_node_cycle_later():
    """Test case where the cycle starts later in the list (A -> B -> C -> D -> E -> C)."""
    # Setup: A(1) -> B(2) -> C(3) -> D(4) -> E(5) -> C(3)
    nodeA = Node(1)
    nodeB = Node(2)
    nodeC = Node(3)
    nodeD = Node(4)
    nodeE = Node(5)

    nodeA.next = nodeB
    nodeB.next = nodeC
    nodeC.next = nodeD
    nodeD.next = nodeE
    nodeE.next = nodeC  # Cycle back to nodeC (value 3)

    result_node = first_cyclic_node(nodeA)
    assert result_node is not None
    assert result_node.val == 3

def test_first_cyclic_node_no_cycle():
    """Test case for a list that has no cycle (linear list)."""
    # Setup: 1 -> 2 -> 3 -> None
    node1 = Node(1)
    node2 = Node(2)
    node3 = Node(3)

    node1.next = node2
    node2.next = node3
    node3.next = None

    result_node = first_cyclic_node(node1)
    assert result_node is None

def test_first_cyclic_node_single_node_no_cycle():
    """Test case for a single node list with no cycle."""
    # Setup: 1 -> None
    node1 = Node(1)
    node1.next = None

    result_node = first_cyclic_node(node1)
    assert result_node is None

def test_first_cyclic_node_empty_head():
    """Test case for an empty head (None input)."""
    # Setup: head is None
    head = None
    result_node = first_cyclic_node(head)
    assert result_node is None

def test_first_cyclic_node_self_loop():
    """Test case for a self-loop (A -> A)."""
    # Setup: 1 -> 1
    node1 = Node(1)
    node1.next = node1

    result_node = first_cyclic_node(node1)
    assert result_node is not None
    assert result_node.val == 1

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import MagicMock
from source_module import Node, first_cyclic_node

# FIX: Test case to cover the initial loop condition where runner or runner.next is None immediately.
def test_first_cyclic_node_empty_head():
    """Tests the case where the head is None (empty list). Should return None."""
    head = None
    assert first_cyclic_node(head) is None

# FIX: Test case to cover the case where the list is just one node (no cycle).
def test_first_cyclic_node_single_node_no_cycle():
    """Tests a list with a single node and no cycle. Should return None."""
    head = Node(1)
    # head.next is None
    assert first_cyclic_node(head) is None

# FIX: Test case to cover a simple linear list (no cycle).
def test_first_cyclic_node_no_cycle():
    """Tests a simple linear list (1 -> 2 -> 3 -> None). Should return None."""
    head = Node(1)
    head.next = Node(2)
    head.next.next = Node(3)
    assert first_cyclic_node(head) is None

# FIX: Test case to cover a self-loop at the head (A -> A).
def test_first_cyclic_node_self_loop():
    """Tests a list where the head points to itself (A -> A). Should return the head node."""
    head = Node('A')
    head.next = head
    result = first_cyclic_node(head)
    assert result is head
    assert result.val == 'A'

# FIX: Test case to cover a cycle where the cycle starts immediately after the head (1 -> 2 -> 1).
def test_first_cyclic_node_cycle_at_head():
    """Tests a cycle where the cycle involves the head node (1 -> 2 -> 1). Should return the node where the cycle closes (Node 1)."""
    node1 = Node(1)
    node2 = Node(2)
    node1.next = node2
    node2.next = node1  # Cycle: 1 -> 2 -> 1
    
    result = first_cyclic_node(node1)
    assert result is node1
    assert result.val == 1

# FIX: Test case to cover a cycle where the cycle is later in the list (A -> B -> C -> D -> E -> C).
def test_first_cyclic_node_cycle_later():
    """Tests the example case provided in the docstring: A -> B -> C -> D -> E -> C. Should return Node C."""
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

# FIX: Test case to cover a longer list with a cycle, ensuring the initial runner/walker setup works correctly.
def test_first_cyclic_node_longer_list():
    """Tests a longer list structure to ensure the Floyd's algorithm correctly identifies the cycle start."""
    # Structure: 1 -> 2 -> 3 -> 4 -> 5 -> 3 (Cycle starts at 3)
    n1 = Node(1)
    n2 = Node(2)
    n3 = Node(3)
    n4 = Node(4)
    n5 = Node(5)

    n1.next = n2
    n2.next = n3
    n3.next = n4
    n4.next = n5
    n5.next = n3  # Cycle: 5 points back to 3

    result = first_cyclic_node(n1)
    assert result is n3
    assert result.val == 3

# FIX: Test case to cover a list where the cycle is formed by the second node pointing back to the head (A -> B -> A).