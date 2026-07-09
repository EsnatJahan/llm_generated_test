from typing import Any, Self
from collections.abc import Iterator
from dataclasses import dataclass
import pytest
from source_module import Node, LinkedList

def test_linked_list_initialization():
    """Test that a newly created LinkedList has a None head."""
    ll = LinkedList()
    assert ll.head is None

def test_add_node_to_empty_list():
    """Test adding the first node to an empty list."""
    ll = LinkedList()
    ll.add_node(10)
    assert ll.head is not None
    assert ll.head.data == 10
    assert ll.head.next_node is None

def test_add_node_to_non_empty_list():
    """Test adding nodes sequentially to a list."""
    ll = LinkedList()
    ll.add_node(1)
    ll.add_node(2)
    ll.add_node(3)
    
    # Based on doctest: tuple(linked_list) should be (1, 2, 3)
    assert list(ll) == [1, 2, 3]
    
    # Verify structure: 1 -> 2 -> 3
    head = ll.head
    assert head.data == 1
    assert head.next_node.data == 2
    assert head.next_node.next_node.data == 3
    assert head.next_node.next_node.next_node is None

def test_add_node_with_mixed_data_types():
    """Test adding nodes with different data types."""
    ll = LinkedList()
    ll.add_node("a")
    ll.add_node(42)
    ll.add_node(None)
    
    assert list(ll) == ["a", 42, None]

def test_iter_empty_list():
    """Test iteration over an empty linked list."""
    ll = LinkedList()
    assert list(ll) == []

def test_iter_single_node_list():
    """Test iteration over a list with a single node."""
    ll = LinkedList()
    ll.add_node(99)
    assert list(ll) == [99]

def test_iter_multi_node_list():
    """Test iteration over a multi-node linked list."""
    ll = LinkedList()
    ll.add_node(1)
    ll.add_node(2)
    ll.add_node(3)
    
    # Based on doctest: tuple(linked_list) should be (1, 2, 3)
    assert list(ll) == [1, 2, 3]

def test_detect_cycle_no_cycle():
    """Test detect_cycle returns False for a list without a cycle."""
    ll = LinkedList()
    ll.add_node(1)
    ll.add_node(2)
    ll.add_node(3)
    ll.add_node(4)
    
    # Based on doctest: detect_cycle() should be False
    assert ll.detect_cycle() is False

def test_detect_cycle_empty_list():
    """Test detect_cycle returns False for an empty list."""
    ll = LinkedList()
    assert ll.detect_cycle() is False

def test_detect_cycle_single_node_no_cycle():
    """Test detect_cycle returns False for a single-node list."""
    ll = LinkedList()
    ll.add_node(10)
    assert ll.detect_cycle() is False

def test_detect_cycle_cycle_at_head_next():
    """Test detect_cycle returns True when a cycle is created between the first two nodes."""
    ll = LinkedList()
    ll.add_node(1)
    ll.add_node(2)
    ll.add_node(3)
    
    head = ll.head
    node1 = head
    node2 = head.next_node
    node3 = node2.next_node
    
    # Create cycle: node3 points back to node2
    node3.next_node = node2
    
    # Based on doctest logic: head.next_node.next_node.next_node = head.next_node
    # Node 1 -> Node 2 -> Node 3 -> Node 2 (Cycle)
    assert ll.detect_cycle() is True