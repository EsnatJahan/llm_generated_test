from __future__ import annotations
from dataclasses import dataclass
import pytest
from source_module import ListNode, is_palindrome, is_palindrome_stack, is_palindrome_dict

@pytest.fixture
def list_1():
    """Fixture for ListNode(1)"""
    return ListNode(1)

@pytest.fixture
def list_1_2():
    """Fixture for ListNode(1, ListNode(2))"""
    return ListNode(1, ListNode(2))

@pytest.fixture
def list_1_2_1():
    """Fixture for ListNode(1, ListNode(2, ListNode(1)))"""
    return ListNode(1, ListNode(2, ListNode(1)))

@pytest.fixture
def list_1_2_2_1():
    """Fixture for ListNode(1, ListNode(2, ListNode(2, ListNode(1))))"""
    return ListNode(1, ListNode(2, ListNode(2, ListNode(1))))

@pytest.fixture
def list_none():
    """Fixture for None head"""
    return None

def test_is_palindrome_empty_list(list_none):
    """Test is_palindrome with an empty list (None head)."""
    assert is_palindrome(list_none) is True

def test_is_palindrome_single_node(list_1):
    """Test is_palindrome with a single node list."""
    assert is_palindrome(list_1) is True

def test_is_palindrome_two_nodes_not_palindrome(list_1_2):
    """Test is_palindrome with a two-node list that is not a palindrome."""
    assert is_palindrome(list_1_2) is False

def test_is_palindrome_palindrome_three_nodes(list_1_2_1):
    """Test is_palindrome with a three-node palindrome list."""
    assert is_palindrome(list_1_2_1) is True

def test_is_palindrome_palindrome_five_nodes(list_1_2_2_1):
    """Test is_palindrome with a five-node palindrome list."""
    assert is_palindrome(list_1_2_2_1) is True

def test_is_palindrome_complex_non_palindrome():
    """Test is_palindrome with a complex list that is not a palindrome."""
    # List: 1 -> 2 -> 1 -> 3 -> 2 -> 1
    head = ListNode(1, ListNode(2, ListNode(1, ListNode(3, ListNode(2, ListNode(1))))))
    assert is_palindrome(head) is False

def test_is_palindrome_stack_empty_list(list_none):
    """Test is_palindrome_stack with an empty list."""
    assert is_palindrome_stack(list_none) is True

def test_is_palindrome_stack_single_node(list_1):
    """Test is_palindrome_stack with a single node list."""
    assert is_palindrome_stack(list_1) is True

def test_is_palindrome_stack_two_nodes_not_palindrome(list_1_2):
    """Test is_palindrome_stack with a two-node list that is not a palindrome."""
    assert is_palindrome_stack(list_1_2) is False

def test_is_palindrome_stack_palindrome_three_nodes(list_1_2_1):
    """Test is_palindrome_stack with a three-node palindrome list."""
    assert is_palindrome_stack(list_1_2_1) is True

def test_is_palindrome_stack_palindrome_five_nodes(list_1_2_2_1):
    """Test is_palindrome_stack with a five-node palindrome list."""
    assert is_palindrome_stack(list_1_2_2_1) is True

def test_is_palindrome_dict_empty_list(list_none):
    """Test is_palindrome_dict with an empty list."""
    assert is_palindrome_dict(list_none) is True

def test_is_palindrome_dict_single_node(list_1):
    """Test is_palindrome_dict with a single node list."""
    assert is_palindrome_dict(list_1) is True

def test_is_palindrome_dict_two_nodes_not_palindrome(list_1_2):
    """Test is_palindrome_dict with a two-node list that is not a palindrome."""
    assert is_palindrome_dict(list_1_2) is False

# --- New tests from Iteration 2 ---
from __future__ import annotations
from dataclasses import dataclass
import pytest
from unittest.mock import MagicMock
from source_module import ListNode, is_palindrome, is_palindrome_stack, is_palindrome_dict

def test_is_palindrome_edge_case_two_nodes_palindrome():
    """Test case for a simple two-node palindrome (e.g., 1 -> 1)."""
    # FIX: Adding a specific test case for a two-node palindrome to ensure logic handles it correctly, although it might be covered by existing tests.
    head = ListNode(1, ListNode(1))
    assert is_palindrome(head) is True

def test_is_palindrome_edge_case_two_nodes_not_palindrome():
    """Test case for a simple two-node non-palindrome (e.g., 1 -> 2)."""
    # FIX: Ensuring the non-palindrome case for two nodes is explicitly tested.
    head = ListNode(1, ListNode(2))
    assert is_palindrome(head) is False

def test_is_palindrome_complex_odd_length_palindrome():
    """Test case for a complex odd-length palindrome (e.g., 1 -> 2 -> 1)."""
    # FIX: Re-testing a known complex palindrome structure to ensure robustness.
    head = ListNode(1, ListNode(2, ListNode(1)))
    assert is_palindrome(head) is True

def test_is_palindrome_complex_even_length_palindrome():
    """Test case for a complex even-length palindrome (e.g., 1 -> 2 -> 2 -> 1)."""
    # FIX: Re-testing a known complex even palindrome structure.