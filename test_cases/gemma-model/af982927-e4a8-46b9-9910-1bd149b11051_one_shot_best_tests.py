import pytest
import random
from source_module import RandomizedSet

def test_initialization():
    """Test that the RandomizedSet initializes correctly with empty lists/dicts."""
    rs = RandomizedSet()
    assert rs.nums == []
    assert rs.idxs == {}

def test_insert_new_element():
    """Test inserting a new element into the set."""
    rs = RandomizedSet()
    assert rs.insert(10) is True
    assert rs.nums == [10]
    assert rs.idxs == {10: 0}

def test_insert_existing_element():
    """Test inserting an element that already exists (should return False and not change state)."""
    rs = RandomizedSet()
    rs.insert(10)
    initial_nums = list(rs.nums)
    initial_idxs = rs.idxs

    assert rs.insert(10) is False
    assert rs.nums == initial_nums
    assert rs.idxs == initial_idxs

def test_insert_multiple_unique_elements():
    """Test inserting multiple unique elements."""
    rs = RandomizedSet()
    assert rs.insert(1) is True
    assert rs.insert(2) is True
    assert rs.insert(3) is True
    assert rs.nums == [1, 2, 3]
    assert rs.idxs == {1: 0, 2: 1, 3: 2}

def test_remove_existing_element():
    """Test removing an element that is present in the set."""
    rs = RandomizedSet()
    rs.insert(10)
    rs.insert(20)
    
    # Initial state check
    assert len(rs.nums) == 2
    assert 10 in rs.idxs
    
    # Remove 10
    assert rs.remove(10) is True
    
    # Check state after removal (10 should be gone, 20 should remain)
    assert 10 not in rs.idxs
    assert rs.nums == [20]
    assert rs.idxs == {20: 0}

def test_remove_non_existing_element():
    """Test attempting to remove an element that is not in the set."""
    rs = RandomizedSet()
    rs.insert(10)
    
    initial_nums = list(rs.nums)
    initial_idxs = rs.idxs
    
    assert rs.remove(99) is False
    
    # State should remain unchanged
    assert rs.nums == initial_nums
    assert rs.idxs == initial_idxs

def test_remove_last_element_case():
    """Test removing the last element, which involves swapping and popping."""
    rs = RandomizedSet()
    rs.insert(10)
    assert rs.remove(10) is True
    assert rs.nums == []
    assert rs.idxs == {}

def test_remove_element_in_middle_case():
    """Test removing an element from the middle of the list."""
    rs = RandomizedSet()
    rs.insert(10)
    rs.insert(20)
    rs.insert(30) # nums=[10, 20, 30], idxs={10:0, 20:1, 30:2}
    
    # Remove 20 (middle element)
    assert rs.remove(20) is True
    
    # Expected state: 10 moves to index 1, 30 moves to index 1, list pops 30
    # nums should be [10, 30]
    # idxs should be {10: 1} (since 10 is now at index 1)
    assert rs.nums == [10, 30]
    assert rs.idxs == {10: 1}

def test_get_random_on_empty_set():
    """Test getting a random element from an empty set (should raise IndexError)."""
    rs = RandomizedSet()
    with pytest.raises(IndexError):
        rs.get_random()

def test_get_random_single_element():
    """Test getting a random element from a set with one element."""
    rs = RandomizedSet()
    rs.insert(42)
    assert rs.get_random() == 42

# --- New tests from Iteration 2 ---
import random
import pytest
from unittest.mock import patch
from source_module import RandomizedSet

def test_initialization_empty():
    """Test that the RandomizedSet initializes correctly with empty lists and dictionaries."""
    rs = RandomizedSet()
    assert rs.nums == []
    assert rs.idxs == {}

def test_insert_new_element():
    """Test inserting a completely new element into the set."""
    """FIX: Ensure a new element is correctly added to both nums and idxs, and returns True."""
    rs = RandomizedSet()
    result = rs.insert(10)
    assert result is True
    assert rs.nums == [10]
    assert rs.idxs == {10: 0}

def test_insert_existing_element():
    """Test attempting to insert an element that already exists."""
    """FIX: Ensure inserting an existing element returns False and the set state remains unchanged."""
    rs = RandomizedSet()
    rs.insert(20)
    initial_nums = list(rs.nums)
    initial_idxs = rs.idxs.copy()

    result = rs.insert(20)
    assert result is False
    assert rs.nums == initial_nums
    assert rs.idxs == initial_idxs

def test_insert_multiple_unique_elements():
    """Test inserting several unique elements sequentially."""
    """FIX: Verify that multiple unique insertions work correctly and indices are assigned sequentially."""
    rs = RandomizedSet()
    assert rs.insert(1) is True
    assert rs.insert(2) is True
    assert rs.insert(3) is True
    assert rs.nums == [1, 2, 3]
    assert rs.idxs == {1: 0, 2: 1, 3: 2}

def test_remove_existing_element():
    """Test removing an element that is present in the set."""
    """FIX: Test standard removal where the element is in the middle of the list."""
    rs = RandomizedSet()
    rs.insert(10)
    rs.insert(20)
    rs.insert(30)
    
    # Remove 20 (middle element)
    result = rs.remove(20)
    assert result is True
    assert rs.nums == [10, 30]
    assert rs.idxs == {10: 0, 30: 1}

def test_remove_non_existing_element():
    """Test attempting to remove an element that is not in the set."""
    """FIX: Ensure removing a non-existent element returns False and the set remains unchanged."""
    rs = RandomizedSet()
    rs.insert(100)
    initial_nums = list(rs.nums)
    initial_idxs = rs.idxs.copy()

    result = rs.remove(999)
    assert result is False
    assert rs.nums == initial_nums
    assert rs.idxs == initial_idxs

def test_remove_last_element_case():
    """Test removing the last element in the list."""
    """FIX: Test the specific case where the element to be removed is the last one."""
    rs = RandomizedSet()
    rs.insert(5)
    rs.insert(15)
    rs.insert(25) # Last element
    
    result = rs.remove(25)
    assert result is True
    assert rs.nums == [5, 15]
    assert rs.idxs == {5: 0, 15: 1}

def test_remove_element_in_middle():
    """Test removing an element that is in the middle of the list."""
    """FIX: Test removal of an element that is not the first or last."""
    rs = RandomizedSet()
    rs.insert(10)
    rs.insert(20)
    rs.insert(30)
    rs.insert(40)
    
    # Remove 20 (middle element)
    result = rs.remove(20)
    assert result is True
    assert rs.nums == [10, 30, 40]
    assert rs.idxs == {10: 0, 30: 1, 40: 2}

def test_remove_first_element():
    """Test removing the first element in the list."""
    """FIX: Test the specific case where the element to be removed is the first one."""
    rs = RandomizedSet()
    rs