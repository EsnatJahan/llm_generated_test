from __future__ import annotations
from dataclasses import dataclass
import pytest
from source_module import ListNode, is_palindrome, is_palindrome_stack, is_palindrome_dict

@pytest.fixture
def list_1():
    """Fixture for a list [1]"""
    return ListNode(1)

@pytest.fixture
def list_1_2():
    """Fixture for a list [1, 2]"""
    return ListNode(1, ListNode(2))

@pytest.fixture
def list_1_2_1():
    """Fixture for a list [1, 2, 1]"""
    return ListNode(1, ListNode(2, ListNode(1)))

@pytest.fixture
def list_1_2_2_1():
    """Fixture for a list [1, 2, 2, 1]"""
    return ListNode(1, ListNode(2, ListNode(2, ListNode(1))))

@pytest.fixture
def list_none():
    """Fixture for an empty list None"""
    return None

@pytest.fixture
def list_complex_palindrome():
    """Fixture for a complex palindrome [1, 2, 1, 3, 2, 1]"""
    return ListNode(1, ListNode(2, ListNode(1, ListNode(3, ListNode(2, ListNode(1))))))

@pytest.fixture
def list_complex_non_palindrome():
    """Fixture for a complex non-palindrome [1, 2, 1, 3, 2, 4]"""
    return ListNode(1, ListNode(2, ListNode(1, ListNode(3, ListNode(2, ListNode(4))))))

def test_is_palindrome_empty_list(list_none):
    """Test is_palindrome with an empty list (None)."""
    assert is_palindrome(list_none) is True

def test_is_palindrome_single_node(list_1):
    """Test is_palindrome with a single node list [1]."""
    assert is_palindrome(list_1) is True

def test_is_palindrome_two_nodes_non_palindrome(list_1_2):
    """Test is_palindrome with a two-node non-palindrome list [1, 2]."""
    assert is_palindrome(list_1_2) is False

def test_is_palindrome_three_nodes_palindrome(list_1_2_1):
    """Test is_palindrome with a three-node palindrome list [1, 2, 1]."""
    assert is_palindrome(list_1_2_1) is True

def test_is_palindrome_five_nodes_palindrome(list_1_2_2_1):
    """Test is_palindrome with a five-node palindrome list [1, 2, 2, 1]."""
    assert is_palindrome(list_1_2_2_1) is True

def test_is_palindrome_complex_palindrome(list_complex_palindrome):
    """Test is_palindrome with a complex palindrome list."""
    assert is_palindrome(list_complex_palindrome) is True

def test_is_palindrome_complex_non_palindrome(list_complex_non_palindrome):
    """Test is_palindrome with a complex non-palindrome list."""
    assert is_palindrome(list_complex_non_palindrome) is False

def test_is_palindrome_stack_empty_list(list_none):
    """Test is_palindrome_stack with an empty list (None)."""
    assert is_palindrome_stack(list_none) is True

def test_is_palindrome_stack_single_node(list_1):
    """Test is_palindrome_stack with a single node list [1]."""
    assert is_palindrome_stack(list_1) is True

def test_is_palindrome_stack_two_nodes_non_palindrome(list_1_2):
    """Test is_palindrome_stack with a two-node non-palindrome list [1, 2]."""
    assert is_palindrome_stack(list_1_2) is False

def test_is_palindrome_stack_three_nodes_palindrome(list_1_2_1):
    """Test is_palindrome_stack with a three-node palindrome list [1, 2, 1]."""
    assert is_palindrome_stack(list_1_2_1) is True

# --- New tests from Iteration 2 ---
from __future__ import annotations
from dataclasses import dataclass
import pytest
from unittest.mock import MagicMock
from source_module import ListNode, is_palindrome, is_palindrome_stack, is_palindrome_dict

# Helper function to create a linked list from a list of values
def create_linked_list(values):
    if not values:
        return None
    head = ListNode(values[0])
    current = head
    for val in values[1:]:
        current.next_node = ListNode(val)
        current = current.next_node
    return head

# --- Tests for is_palindrome ---

def test_is_palindrome_complex_palindrome_from_docs():
    """
    FIX: Testing the complex palindrome case from the docstring to ensure correctness.
    Input: ListNode(1, ListNode(2, ListNode(2, ListNode(1))))
    Expected: True
    """
    head = create_linked_list([1, 2, 2, 1])
    assert is_palindrome(head) is True

def test_is_palindrome_edge_case_single_node():
    """
    Testing the edge case of a single node list.
    Input: ListNode(1)
    Expected: True (Covered by docstring, ensuring path is hit)
    """
    head = ListNode(1)
    assert is_palindrome(head) is True

def test_is_palindrome_edge_case_empty_list():
    """
    Testing the edge case of an empty list (None head).
    Input: None
    Expected: True (Covered by docstring)
    """
    assert is_palindrome(None) is True

def test_is_palindrome_non_palindrome_simple():
    """
    Testing a simple non-palindrome case.
    Input: ListNode(1, ListNode(2))
    Expected: False (Covered by docstring)
    """
    head = create_linked_list([1, 2])
    assert is_palindrome(head) is False

def test_is_palindrome_non_palindrome_longer():
    """
    Testing a longer non-palindrome case to ensure the comparison logic works correctly.
    Input: ListNode(1, ListNode(2, ListNode(3)))
    Expected: False
    """
    head = create_linked_list([1, 2, 3])
    assert is_palindrome(head) is False

def test_is_palindrome_complex_non_palindrome():
    """
    Testing a complex list that is not a palindrome.
    Input: ListNode(1, ListNode(2, ListNode(3)))
    Expected: False
    """
    head = create_linked_list([1, 2, 3])
    assert is_palindrome(head) is False

# --- Tests for is_palindrome_stack ---

def test_is_palindrome_stack_empty_list():
    """
    Testing the empty list case for is_palindrome_stack.
    Input: None
    Expected: True (Covered by docstring)
    """
    assert is_palindrome_stack(None) is True

def test_is_palindrome_stack_single_node():
    """
    Testing the single node list case for is_palindrome_stack.
    Input: ListNode(1)
    Expected: True (Covered by docstring)
    """
    head = ListNode(1)
    assert is_palindrome_stack(head) is True

def test_is_palindrome_stack_two_nodes_non_palindrome():
    """
    Testing a two-node non-palindrome list for is_palindrome_stack.
    Input: ListNode(1, ListNode(2))
    Expected: False (Covered by docstring)
    """
    head = create_linked_list([1, 2])
    assert is_palindrome_stack(head) is False

def test_is_palindrome_stack_palindrome_odd_length():
    """
    Testing an odd-length palindrome list for is_palindrome_stack.
    Input: ListNode(1, ListNode(2, ListNode(1)))
    Expected: True (Covered by docstring)
    """
    head = create_linked_list([1, 2, 1])
    assert is_palindrome_stack(head) is True