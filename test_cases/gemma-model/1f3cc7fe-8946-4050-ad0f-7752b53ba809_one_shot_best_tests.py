from __future__ import annotations
from typing import Any
import pytest
from source_module import Node, ContainsLoopError

def test_node_initialization():
    """Test that a Node is initialized correctly with data and None next_node."""
    node = Node("test_data")
    assert node.data == "test_data"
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

    # Test iteration yields data in order
    result = list(node1)
    assert result == [1, 2, 3]

def test_node_iteration_with_loop():
    """Test that iteration raises ContainsLoopError when a loop is present."""
    # Setup: Node(1) -> Node(2) -> Node(3) -> Node(2) (Loop)
    node1 = Node(1)
    node2 = Node(2)
    node3 = Node(3)

    node1.next_node = node2
    node2.next_node = node3
    node3.next_node = node2  # Creates the loop

    # Test that iteration raises ContainsLoopError
    with pytest.raises(ContainsLoopError):
        list(node1)

def test_has_loop_no_loop():
    """Test has_loop returns False for a standard linear list."""
    # Setup: Node(1) -> Node(2) -> Node(3) -> None
    root_node = Node(1)
    node2 = Node(2)
    node3 = Node(3)

    root_node.next_node = node2
    node2.next_node = node3
    node3.next_node = None

    assert root_node.has_loop is False

def test_has_loop_self_loop():
    """Test has_loop returns True for a self-referencing loop."""
    # Setup: Node(1) -> Node(2) -> Node(1) (Loop)
    root_node = Node(1)
    node2 = Node(2)

    root_node.next_node = node2
    node2.next_node = root_node  # Creates the loop

    assert root_node.has_loop is True

def test_has_loop_immediate_self_loop():
    """Test has_loop returns True for a node pointing to itself."""
    # Setup: Node(1) -> Node(1) (Loop)
    root_node = Node(1)
    root_node.next_node = root_node

    assert root_node.has_loop is True

def test_has_loop_empty_list():
    """Test has_loop returns False for an empty list (Node with None next)."""
    root_node = Node(10)
    root_node.next_node = None
    assert root_node.has_loop is False