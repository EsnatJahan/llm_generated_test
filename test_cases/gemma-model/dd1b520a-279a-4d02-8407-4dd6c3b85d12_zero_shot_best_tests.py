from __future__ import annotations
from typing import Any
from collections.abc import Iterator
from dataclasses import dataclass
import pytest
from source_module import Node, LinkedList

def test_linked_list_initial_state():
    """Test that a newly created LinkedList is empty."""
    linked_list = LinkedList()
    assert linked_list.head is None

def test_linked_list_iter_empty():
    """Test __iter__ on an empty linked list."""
    linked_list = LinkedList()
    assert list(linked_list) == []

def test_linked_list_iter_single_element():
    """Test __iter__ on a linked list with one element."""
    linked_list = LinkedList()
    linked_list.push(42)
    assert list(linked_list) == [42]

def test_linked_list_iter_multiple_elements():
    """Test __iter__ on a linked list with multiple elements, checking order."""
    linked_list = LinkedList()
    linked_list.push(5)
    linked_list.push(4)
    linked_list.push(3)
    linked_list.push(2)
    linked_list.push(1)
    assert list(linked_list) == [1, 2, 3, 4, 5]

def test_linked_list_len_empty():
    """Test __len__ on an empty linked list."""
    linked_list = LinkedList()
    assert len(linked_list) == 0

def test_linked_list_len_single_element():
    """Test __len__ on a linked list with one element."""
    linked_list = LinkedList()
    linked_list.push(0)
    assert len(linked_list) == 1

def test_push_single_element():
    """Test push operation with a single element."""
    linked_list = LinkedList()
    linked_list.push(100)
    assert list(linked_list) == [100]
    assert len(linked_list) == 1
    assert linked_list.head.data == 100
    assert linked_list.head.next_node is None

def test_push_multiple_elements_order():
    """Test push operation sequence to verify correct order (LIFO behavior for push)."""
    linked_list = LinkedList()
    linked_list.push(5)
    linked_list.push(4)
    linked_list.push(3)
    linked_list.push(2)
    linked_list.push(1)
    # Expected order: [1, 2, 3, 4, 5]
    assert list(linked_list) == [1, 2, 3, 4, 5]
    assert linked_list.head.data == 1
    assert linked_list.head.next_node.data == 2
    assert linked_list.head.next_node.next_node.data == 3
    assert linked_list.head.next_node.next_node.next_node.data == 4
    assert linked_list.head.next_node.next_node.next_node.next_node.data == 5
    assert len(linked_list) == 5

def test_push_with_duplicates():
    """Test push operation when pushing duplicate data."""
    linked_list = LinkedList()
    linked_list.push(5)
    linked_list.push(5)
    assert list(linked_list) == [5, 5]
    assert len(linked_list) == 2
    assert linked_list.head.data == 5
    assert linked_list.head.next_node.data == 5

def test_swap_nodes_both_present():
    """Test swap_nodes when both target data values exist in the list."""
    linked_list = LinkedList()
    linked_list.push(5)
    linked_list.push(4)
    linked_list.push(3)
    linked_list.push(2)
    linked_list.push(1)
    # Initial state: [1, 2, 3, 4, 5] (Head points to 1)
    
    linked_list.swap_nodes(1, 5)
    # Expected state: [5, 2, 3, 4, 1] (Head points to 5)
    assert tuple(linked_list) == (5, 2, 3, 4, 1)

# --- New tests from Iteration 2 ---
from __future__ import annotations
from typing import Any
from collections.abc import Iterator
from dataclasses import dataclass
import pytest
from unittest.mock import patch
from source_module import Node, LinkedList

def test_linked_list_iter_empty():
    """Test that iterating over an empty LinkedList yields nothing."""
    # FIX: This test is likely already passing, but ensuring coverage for the empty list case.
    linked_list = LinkedList()
    assert list(linked_list) == []

def test_linked_list_iter_single_element():
    """Test iteration on a list with a single element."""
    # FIX: Ensuring iteration works correctly for a single element.
    linked_list = LinkedList()
    linked_list.push(42)
    assert list(linked_list) == [42]

def test_linked_list_iter_multiple_elements():
    """Test iteration on a list with multiple elements in push order."""
    # FIX: Ensuring iteration follows the push order (LIFO structure for head).
    linked_list = LinkedList()
    linked_list.push(5)
    linked_list.push(4)
    linked_list.push(3)
    linked_list.push(2)
    linked_list.push(1)
    assert list(linked_list) == [1, 2, 3, 4, 5]

def test_linked_list_len_empty():
    """Test that the length of an empty LinkedList is 0."""
    # FIX: Ensuring length calculation for an empty list is correct.
    linked_list = LinkedList()
    assert len(linked_list) == 0

def test_linked_list_len_single_element():
    """Test that the length of a LinkedList with one element is 1."""
    # FIX: Ensuring length calculation for a single element is correct.
    linked_list = LinkedList()
    linked_list.push(0)
    assert len(linked_list) == 1

def test_push_single_element():
    """Test pushing a single element and verifying the list content."""
    # FIX: Verifying push operation correctly sets the head and updates length.
    linked_list = LinkedList()
    linked_list.push(99)
    assert list(linked_list) == [99]
    assert len(linked_list) == 1

def test_push_multiple_elements():
    """Test pushing multiple elements in sequence to verify order."""
    # FIX: Verifying the sequence of pushes results in the expected reversed order in the list.
    linked_list = LinkedList()
    linked_list.push(5)
    linked_list.push(4)
    linked_list.push(3)
    linked_list.push(2)
    linked_list.push(1)
    assert list(linked_list) == [1, 2, 3, 4, 5]

def test_swap_nodes_both_present():
    """Test swapping two nodes when both data values exist in the list."""
    # FIX: Testing the primary successful swap case as described in the docstring.
    linked_list = LinkedList()
    linked_list.push(5)
    linked_list.push(4)
    linked_list.push(3)
    linked_list.push(2)
    linked_list.push(1)
    # Initial state: [1, 2, 3, 4, 5] (Head points to 1)
    
    # Swap 1 (head) and 5 (tail)
    linked_list.swap_nodes(1, 5)
    # Expected result: (5, 2, 3, 4, 1)
    assert tuple(linked_list) == (5, 2, 3, 4, 1)

def test_swap_nodes_one_present_one_absent():
    """Test swapping when one value exists and the other does not."""
    # FIX: Testing the case where swap_nodes should return None (as per docstring example).
    second_list = LinkedList()
    second_list.push(6)
    second_list.push(7)
    second_list.push(8)
    second_list.push(9)
    
    # Try swapping 1 (absent) and 6 (present)
    result = second_list.swap_nodes(1, 6)
    assert result is None
    # Verify list is unchanged
    assert list(second_list) == [6, 7, 8, 9]