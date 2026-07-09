from typing import Any, Self
from collections.abc import Iterator
from dataclasses import dataclass
import pytest
from source_module import Node, LinkedList

def test_linked_list_initialization():
    """Tests that a newly created LinkedList has a None head."""
    ll = LinkedList()
    assert ll.head is None

def test_add_node_to_empty_list():
    """Tests adding the first node to an empty list."""
    ll = LinkedList()
    ll.add_node(10)
    assert ll.head is not None
    assert ll.head.data == 10
    assert ll.head.next_node is None

def test_add_node_to_non_empty_list():
    """Tests adding nodes sequentially to a list."""
    ll = LinkedList()
    ll.add_node(1)
    ll.add_node(2)
    ll.add_node(3)
    
    # Based on doctest: tuple(linked_list) should be (1, 2, 3)
    assert list(ll) == [1, 2, 3]
    
    # Verify structure
    head = ll.head
    assert head.data == 1
    assert head.next_node.data == 2
    assert head.next_node.next_node.data == 3
    assert head.next_node.next_node.next_node is None

def test_add_node_with_mixed_data_types():
    """Tests adding nodes with different data types."""
    ll = LinkedList()
    ll.add_node("a")
    ll.add_node(42)
    ll.add_node(None)
    
    assert list(ll) == ["a", 42, None]

def test_iter_empty_list():
    """Tests iteration on an empty list."""
    ll = LinkedList()
    assert list(ll) == []

def test_iter_single_node_list():
    """Tests iteration on a list with a single node."""
    ll = LinkedList()
    ll.add_node(99)
    assert list(ll) == [99]

def test_iter_multi_node_list():
    """Tests iteration on a multi-node list."""
    ll = LinkedList()
    ll.add_node(1)
    ll.add_node(2)
    ll.add_node(3)
    assert list(ll) == [1, 2, 3]

def test_detect_cycle_no_cycle():
    """Tests cycle detection on a list without a cycle."""
    ll = LinkedList()
    ll.add_node(1)
    ll.add_node(2)
    ll.add_node(3)
    ll.add_node(4)
    
    assert ll.detect_cycle() is False

def test_detect_cycle_empty_list():
    """Tests cycle detection on an empty list."""
    ll = LinkedList()
    assert ll.detect_cycle() is False

def test_detect_cycle_single_node_no_cycle():
    """Tests cycle detection on a single-node list."""
    ll = LinkedList()
    ll.add_node(10)
    assert ll.detect_cycle() is False

def test_detect_cycle_self_loop_cycle():
    """Tests cycle detection where the head points to itself (self-loop)."""
    ll = LinkedList()
    node1 = Node(1)
    ll.head = node1
    node1.next_node = node1  # Create cycle
    
    assert ll.detect_cycle() is True

def test_detect_cycle_two_node_cycle():
    """Tests cycle detection where the second node points back to the first."""
    ll = LinkedList()
    node1 = Node(1)
    node2 = Node(2)
    ll.head = node1
    node1.next_node = node2
    node2.next_node = node1  # Create cycle (1 -> 2 -> 1)
    
    assert ll.detect_cycle() is True

def test_detect_cycle_longer_cycle():
    """Tests cycle detection on a longer list structure with a cycle."""
    ll = LinkedList()
    node1 = Node(1)
    node2 = Node(2)
    node3 = Node(3)
    node4 = Node(4)
    ll.head = node1
    node1.next_node = node2