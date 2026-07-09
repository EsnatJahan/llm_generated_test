from typing import TypeVar
from __future__ import annotations
from sys import maxsize
import pytest
from source_module import (
    get_parent_position,
    get_child_left_position,
    get_child_right_position,
    MinPriorityQueue,
    GraphUndirectedWeighted,
    prims_algo,
)

# --- Tests for get_parent_position ---

def test_get_parent_position_case_1():
    """Test get_parent_position for position 1, expecting 0 based on doctest."""
    assert get_parent_position(1) == 0

def test_get_parent_position_case_2():
    """Test get_parent_position for position 2, expecting 0 based on doctest."""
    assert get_parent_position(2) == 0

def test_get_parent_position_odd_position():
    """Test get_parent_position for an odd position (e.g., 3) expecting 1."""
    # (3 - 1) // 2 = 1
    assert get_parent_position(3) == 1

def test_get_parent_position_even_position():
    """Test get_parent_position for an even position (e.g., 4) expecting 1."""
    # (4 - 1) // 2 = 1 (integer division)
    assert get_parent_position(4) == 1

def test_get_parent_position_zero_position():
    """Test get_parent_position for position 0."""
    # (0 - 1) // 2 = -1 // 2 = -1
    assert get_parent_position(0) == -1

# --- Tests for get_child_left_position ---

def test_get_child_left_position_case_0():
    """Test get_child_left_position for position 0, expecting 1 based on doctest."""
    assert get_child_left_position(0) == 1

def test_get_child_left_position_case_1():
    """Test get_child_left_position for position 1, expecting 3."""
    # (2 * 1) + 1 = 3
    assert get_child_left_position(1) == 3

def test_get_child_left_position_case_2():
    """Test get_child_left_position for position 2, expecting 5."""
    # (2 * 2) + 1 = 5
    assert get_child_left_position(2) == 5

# --- Tests for get_child_right_position ---

def test_get_child_right_position_case_0():
    """Test get_child_right_position for position 0, expecting 2 based on doctest."""
    assert get_child_right_position(0) == 2

def test_get_child_right_position_case_1():
    """Test get_child_right_position for position 1, expecting 4."""
    # (2 * 1) + 2 = 4
    assert get_child_right_position(1) == 4

def test_get_child_right_position_case_2():
    """Test get_child_right_position for position 2, expecting 6."""
    # (2 * 2) + 2 = 6
    assert get_child_right_position(2) == 6

# --- Tests for MinPriorityQueue ---

class TestMinPriorityQueue:
    """Tests for the MinPriorityQueue class."""

    def test_initialization_and_length(self):
        """Test initialization, is_empty, and __len__."""
        queue = MinPriorityQueue()
        assert queue.is_empty() is True
        assert len(queue) == 0
        assert repr(queue) == "[]"

    def test_push_and_length(self):
        """Test pushing elements and checking length."""
        queue = MinPriorityQueue()
        queue.push("A", 100)
        assert not queue.is_empty()
        assert len(queue) == 1
        assert repr(queue) == [('A', 100)]

        queue.push("B", 50)
        assert len(queue) == 2
        assert repr(queue) == [('A', 100), ('B', 50)]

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

def test_get_parent_position_boundary_case_1():
    """Test get_parent_position for position 1, which should return 0."""
    # FIX: Ensuring the documented case for position 1 is explicitly tested.
    assert get_parent_position(1) == 0

def test_get_parent_position_boundary_case_2():
    """Test get_parent_position for position 2, which should return 0."""
    # FIX: Ensuring the documented case for position 2 is explicitly tested.
    assert get_parent_position(2) == 0

def test_get_parent_position_odd_position():
    """Test get_parent_position for an odd position (e.g., 3 -> 1)."""
    # FIX: Testing an odd position to ensure the integer division logic is correct.
    assert get_parent_position(3) == 1

def test_get_parent_position_even_position():
    """Test get_parent_position for an even position (e.g., 4 -> 1)."""
    # FIX: Testing an even position to ensure the integer division logic is correct.
    assert get_parent_position(4) == 1

def test_get_parent_position_zero_position():
    """Test get_parent_position for position 0, which should result in -1 (0 // 2 = 0)."""
    # FIX: Testing the zero boundary case. (0 - 1) // 2 = -1 // 2 = -1 in Python integer division.
    # Based on the implementation: (0 - 1) // 2 = -1.
    assert get_parent_position(0) == -1

# --- Tests for child position helpers ---

def test_get_child_left_position_zero():
    """Test get_child_left_position for position 0, which should return 1."""
    # FIX: Testing the documented case for position 0.
    assert get_child_left_position(0) == 1

def test_get_child_left_position_one():
    """Test get_child_left_position for position 1, which should return 3."""
    # FIX: Testing the next position to ensure the formula (2*1 + 1 = 3) is correct.
    assert get_child_left_position(1) == 3

def test_get_child_right_position_zero():
    """Test get_child_right_position for position 0, which should return 2."""
    # FIX: Testing the documented case for position 0.
    assert get_child_right_position(0) == 2

def test_get_child_right_position_one():
    """Test get_child_right_position for position 1, which should return 3."""
    # FIX: Testing the next position to ensure the formula (2*1 + 2 = 4) is correct. Wait, (2*1 + 2 = 4).
    # Re-checking implementation: (2 * position) + 2. For position 1: 2*1 + 2 = 4.
    assert get_child_right_position(1) == 4

# --- Tests for MinPriorityQueue ---

class TestMinPriorityQueue:
    """Tests for the MinPriorityQueue class functionality."""

    def test_is_empty_init(self):
        """Test that a newly initialized queue is empty."""
        queue = MinPriorityQueue[int]()
        assert queue.is_empty() is True

    def test_push_and_length(self):
        """Test pushing elements and checking the queue length."""
        queue = MinPriorityQueue[int]()
        queue.push(10, 100)
        assert queue.is_empty() is False
        assert len(queue) == 1

    def test_extract_min_basic(self):
        """Test basic extraction of the minimum element."""
        queue = MinPriorityQueue[int]()
        queue.push(1, 1000)
        queue.push(2, 100)
        
        #