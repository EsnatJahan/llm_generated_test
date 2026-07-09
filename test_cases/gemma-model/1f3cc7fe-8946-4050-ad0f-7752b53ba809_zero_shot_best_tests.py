from __future__ import annotations
from typing import Any
import pytest
from source_module import Node, ContainsLoopError

def test_node_initialization():
    """Test that a Node is initialized correctly with data and next_node as None."""
    node = Node(42)
    assert node.data == 42
    assert node.next_node is None

def test_node_iteration_no_loop():
    """Test iteration on a simple, non-looping linked list."""
    # Setup: Node(1) -> Node(2) -> Node(3) -> None
    node1 = Node(1)
    node2 = Node(2)
    node3 = Node(3)

    node1.next_node = node2
    node2.next_node = node3
    node3.next_node = None

    expected_data = [1, 2, 3]
    actual_data = list(node1)
    assert actual_data == expected_data

def test_node_iteration_with_self_loop():
    """Test that iteration raises ContainsLoopError when a self-loop is present."""
    # Setup: Node(1) -> Node(2) -> Node(1)
    node1 = Node(1)
    node2 = Node(2)

    node1.next_node = node2
    node2.next_node = node1  # Creates a loop

    with pytest.raises(ContainsLoopError):
        list(node1)

def test_node_has_loop_no_loop():
    """Test has_loop returns False for a standard linear list."""
    # Setup: Node(1) -> Node(2) -> Node(3) -> None
    root_node = Node(1)
    node2 = Node(2)
    node3 = Node(3)

    root_node.next_node = node2
    node2.next_node = node3
    node3.next_node = None

    assert root_node.has_loop is False

def test_node_has_loop_simple_self_loop():
    """Test has_loop returns True for a direct self-loop."""
    # Setup: Node(1) -> Node(1)
    root_node = Node(1)
    root_node.next_node = root_node

    assert root_node.has_loop is True

def test_node_has_loop_longer_cycle():
    """Test has_loop returns True for a longer cycle."""
    # Setup: Node(1) -> Node(2) -> Node(3) -> Node(2) (Loop at Node(2))
    node1 = Node(1)
    node2 = Node(2)
    node3 = Node(3)

    node1.next_node = node2
    node2.next_node = node3
    node3.next_node = node2  # Loop back to node2

    assert node1.has_loop is True

def test_node_has_loop_empty_list():
    """Test has_loop returns False for an empty list (Node with next_node=None)."""
    root_node = Node(99)
    assert root_node.has_loop is False