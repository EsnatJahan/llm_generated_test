from __future__ import annotations
from sys import maxsize
import pytest
from source_module import (
    get_parent_position,
    get_child_left_position,
    get_child_right_position,
    MinPriorityQueue,
    GraphUndirectedWeighted,
    prims_algo
)
from typing import Any

# --- Tests for heap helper functions ---

def test_get_parent_position_known_values():
    """Test get_parent_position against known values from documentation."""
    assert get_parent_position(1) == 0
    assert get_parent_position(2) == 0
    # Test boundary/edge cases based on formula (position - 1) // 2
    assert get_parent_position(0) == -1 # Based on formula, though context implies positive indices

def test_get_child_left_position_known_values():
    """Test get_child_left_position against known values from documentation."""
    assert get_child_left_position(0) == 1
    # Test other positions
    assert get_child_left_position(1) == 3
    assert get_child_left_position(2) == 5

def test_get_child_right_position_known_values():
    """Test get_child_right_position against known values from documentation."""
    assert get_child_right_position(0) == 2
    # Test other positions
    assert get_child_right_position(1) == 4
    assert get_child_right_position(2) == 6

# --- Tests for MinPriorityQueue ---

@pytest.fixture
def min_pq():
    """Fixture to provide a fresh MinPriorityQueue instance."""
    return MinPriorityQueue()

def test_min_priority_queue_initialization_and_length(min_pq: MinPriorityQueue):
    """Test the initialization state and __len__ method."""
    assert min_pq.is_empty() == True
    assert len(min_pq) == 0
    assert min_pq.__repr__() == "[]"

def test_min_priority_queue_is_empty(min_pq: MinPriorityQueue):
    """Test is_empty method when the queue is empty."""
    assert min_pq.is_empty() == True

def test_min_priority_queue_push_and_length(min_pq: MinPriorityQueue):
    """Test pushing elements and checking the length."""
    min_pq.push("A", 100)
    assert min_pq.is_empty() == False
    assert len(min_pq) == 1

    min_pq.push("B", 50)
    assert len(min_pq) == 2

def test_min_priority_queue_extract_min_order(min_pq: MinPriorityQueue):
    """Test extract_min returns elements in order of priority (lowest weight first)."""
    min_pq.push("A", 1000)
    min_pq.push("B", 100)
    min_pq.push("C", 4000)
    min_pq.push("D", 3000)

    # Expected order of extraction based on weights: B(100), D(3000), A(1000), C(4000) -> Wait, weights are priorities.
    # Lowest weight is highest priority.
    # Weights: B=100, D=3000, A=1000, C=4000
    # Correct order: B (100), A (1000), D (3000), C (4000)

    assert min_pq.extract_min() == "B"
    assert min_pq.extract_min() == "A"
    assert min_pq.extract_min() == "D"
    assert min_pq.extract_min() == "C"
    assert min_pq.is_empty() == True

def test_min_priority_queue_update_key_and_bubble_up(min_pq: MinPriorityQueue):
    """Test update_key causes a bubble_up operation."""
    min_pq.push("X", 100) # Position 0
    min_pq.push("Y", 500) # Position 1 (Parent of X)
    min_pq.push("Z", 1000) # Position 2 (Sibling of X)

# --- New tests from Iteration 2 ---
from typing import TypeVar
from __future__ import annotations
from sys import maxsize
import pytest
from unittest.mock import patch
from source_module import (
    get_parent_position,
    get_child_left_position,
    get_child_right_position,
    MinPriorityQueue,
    GraphUndirectedWeighted,
    prims_algo,
)

# --- Tests for get_parent_position ---

def test_get_parent_position_standard_case():
    """Test get_parent_position for an odd position (e.g., 3 -> 1)."""
    # FIX: Test a case not explicitly covered by doctests (position 3)
    assert get_parent_position(3) == 1

def test_get_parent_position_boundary_case_1():
    """Test get_parent_position for position 1 (boundary case)."""
    # This is covered by doctest but good to confirm.
    assert get_parent_position(1) == 0

def test_get_parent_position_boundary_case_2():
    """Test get_parent_position for position 2 (boundary case)."""
    # This is covered by doctest but good to confirm.
    assert get_parent_position(2) == 0

def test_get_parent_position_large_number():
    """Test get_parent_position for a larger number."""
    # Test position 10 -> (10-1)//2 = 4
    assert get_parent_position(10) == 4

# --- Tests for get_child_left_position ---

def test_get_child_left_position_zero_boundary():
    """Test get_child_left_position for position 0 (boundary case)."""
    # This is covered by doctest.
    assert get_child_left_position(0) == 1

def test_get_child_left_position_odd_position():
    """Test get_child_left_position for an odd position (e.g., 1 -> 3)."""
    # Test position 1 -> (2*1) + 1 = 3
    assert get_child_left_position(1) == 3

def test_get_child_left_position_even_position():
    """Test get_child_left_position for an even position (e.g., 2 -> 5)."""
    # Test position 2 -> (2*2) + 1 = 5
    assert get_child_left_position(2) == 5

# --- Tests for get_child_right_position ---

def test_get_child_right_position_zero_boundary():
    """Test get_child_right_position for position 0 (boundary case)."""
    # This is covered by doctest.
    assert get_child_right_position(0) == 2

def test_get_child_right_position_odd_position():
    """Test get_child_right_position for an odd position (e.g., 1 -> 3)."""
    # Test position 1 -> (2*1) + 2 = 4
    assert get_child_right_position(1) == 4

def test_get_child_right_position_even_position():
    """Test get_child_right_position for an even position (e.g., 2 -> 6)."""
    # Test position 2 -> (2*2) + 2 = 6
    assert get_child_right_position(2) == 6

# --- Tests for MinPriorityQueue ---

@pytest.fixture
def mpq():
    """Fixture to provide a fresh MinPriorityQueue instance."""
    return MinPriorityQueue()

def test_min_priority_queue_initialization_and_length(mpq):
    """Test initialization sets elements to 0 and length to 0."""
    assert mpq.is_empty() == True
    assert len(mpq) == 0

def test_min_priority_queue_push_and_length(mpq):
    """Test pushing elements correctly updates length and state."""
    mpq.push(1, 1000)
    assert len(mpq) == 1
    assert mpq.elements == 1

    mpq.push(2, 100)
    assert len(mpq) == 2
    assert mpq.elements == 2