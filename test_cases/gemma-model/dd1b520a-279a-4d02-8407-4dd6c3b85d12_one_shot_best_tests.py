from __future__ import annotations
from typing import Any
from collections.abc import Iterator
from dataclasses import dataclass
import pytest
from source_module import LinkedList, Node

def test_initial_state_and_len():
    """Test that a newly created LinkedList is empty and has length 0."""
    ll = LinkedList()
    assert len(ll) == 0
    assert list(ll) == []

def test_iter_on_empty_list():
    """Test that iterating over an empty LinkedList yields nothing."""
    ll = LinkedList()
    assert list(ll) == []

def test_iter_after_push_single_element():
    """Test iteration after pushing a single element."""
    ll = LinkedList()
    ll.push(42)
    assert list(ll) == [42]

def test_iter_after_multiple_pushes_order_check():
    """Test iteration order after multiple pushes (LIFO behavior for push)."""
    ll = LinkedList()
    ll.push(5)
    ll.push(4)
    ll.push(3)
    ll.push(2)
    ll.push(1)
    # Expected order: [1, 2, 3, 4, 5] based on documentation example
    assert list(ll) == [1, 2, 3, 4, 5]

def test_push_single_element():
    """Test pushing a single element and checking length and iteration."""
    ll = LinkedList()
    ll.push(100)
    assert len(ll) == 1
    assert list(ll) == [100]

def test_push_multiple_elements_order():
    """Test pushing multiple elements and verifying the resulting order."""
    ll = LinkedList()
    ll.push(5)
    ll.push(4)
    ll.push(3)
    ll.push(2)
    ll.push(1)
    assert list(ll) == [1, 2, 3, 4, 5]

def test_push_with_mixed_data_types():
    """Test pushing elements of different data types."""
    ll = LinkedList()
    ll.push(1)
    ll.push("two")
    ll.push(3.0)
    assert list(ll) == [3.0, "two", 1]

def test_swap_nodes_both_present():
    """Test swapping two existing nodes in the list."""
    ll = LinkedList()
    ll.push(5)
    ll.push(4)
    ll.push(3)
    ll.push(2)
    ll.push(1)
    # Initial state: (1, 2, 3, 4, 5)
    
    # Swap 1 (head) and 5 (tail)
    ll.swap_nodes(1, 5)
    # Expected state: (5, 2, 3, 4, 1) based on documentation
    assert tuple(ll) == (5, 2, 3, 4, 1)

def test_swap_nodes_same_data_values():
    """Test swapping a node with itself should result in no change."""
    ll = LinkedList()
    ll.push(10)
    ll.push(20)
    ll.push(30)
    
    # Swap 20 with 20
    ll.swap_nodes(20, 20)
    assert tuple(ll) == (20, 10, 30)

def test_swap_nodes_one_present_one_absent():
    """Test swapping one existing node with a non-existent node."""
    ll = LinkedList()
    ll.push(6)
    ll.push(7)
    ll.push(8)
    ll.push(9)
    
    # Try to swap 1 (absent) and 6 (present)
    result = ll.swap_nodes(1, 6)
    assert result is None
    # List should remain unchanged
    assert list(ll) == [6, 7, 8, 9]

    # Try to swap 9 (present) and 1 (absent)
    result = ll.swap_nodes(9, 1)
    assert result is None
    assert list(ll) == [6, 7, 8, 9]

def test_swap_nodes_both_absent():
    """Test swapping two non-existent nodes."""

# --- New tests from Iteration 2 ---
from __future__ import annotations
from typing import Any
from collections.abc import Iterator
from dataclasses import dataclass
import pytest
from unittest.mock import patch
from source_module import LinkedList, Node

def test_linked_list_initial_state_and_len():
    """
    Test the initial state of an empty LinkedList and its length.
    Derived from doctests:
    >>> linked_list = LinkedList()
    >>> len(linked_list)
    0
    """
    linked_list = LinkedList()
    assert len(linked_list) == 0

def test_iter_on_empty_list():
    """
    Test the iterator behavior on an empty LinkedList.
    Derived from doctests:
    >>> list(linked_list)
    []
    """
    linked_list = LinkedList()
    assert list(linked_list) == []

def test_iter_after_push_single_element():
    """
    Test the iterator behavior after pushing a single element.
    Derived from doctests:
    >>> linked_list = LinkedList()
    >>> linked_list.push(0)
    >>> tuple(linked_list)
    (0,)
    """
    linked_list = LinkedList()
    linked_list.push(0)
    assert list(linked_list) == [0]

def test_iter_after_multiple_pushes_order_check():
    """
    Test the iterator behavior after pushing multiple elements to ensure LIFO order (head is the last pushed element).
    Derived from doctests:
    >>> linked_list = LinkedList()
    >>> linked_list.push(5)
    >>> linked_list.push(4)
    >>> linked_list.push(3)
    >>> linked_list.push(2)
    >>> linked_list.push(1)
    >>> list(linked_list)
    [1, 2, 3, 4, 5]
    """
    linked_list = LinkedList()
    linked_list.push(5)
    linked_list.push(4)
    linked_list.push(3)
    linked_list.push(2)
    linked_list.push(1)
    assert list(linked_list) == [1, 2, 3, 4, 5]

def test_push_single_element():
    """
    Test the push method with a single element.
    Derived from doctests:
    >>> linked_list = LinkedList()
    >>> linked_list.push(5)
    """
    linked_list = LinkedList()
    linked_list.push(5)
    assert list(linked_list) == [5]
    assert len(linked_list) == 1

def test_push_multiple_elements_order():
    """
    Test the push method with multiple elements to verify the correct order (LIFO structure).
    Derived from doctests:
    >>> linked_list = LinkedList()
    >>> linked_list.push(5)
    >>> linked_list.push(4)
    >>> linked_list.push(3)
    >>> linked_list.push(2)
    >>> linked_list.push(1)
    >>> list(linked_list)
    [1, 2, 3, 4, 5]
    """
    linked_list = LinkedList()
    linked_list.push(5)
    linked_list.push(4)
    linked_list.push(3)
    linked_list.push(2)
    linked_list.push(1)
    assert list(linked_list) == [1, 2, 3, 4, 5]

def test_push_with_mixed_data_types():
    """
    Test the push method with mixed data types (e.g., integers and strings).
    This checks robustness for the 'Any' type hint.
    """
    linked_list = LinkedList()
    linked_list.push(10)
    linked_list.push("hello")
    linked_list.push(3.14)
    assert list(linked_list) == [3.14, "hello", 10]