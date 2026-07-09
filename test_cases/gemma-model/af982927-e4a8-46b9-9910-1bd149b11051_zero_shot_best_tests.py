import pytest
import random
from source_module import RandomizedSet

@pytest.fixture
def randomized_set():
    """Fixture to provide a fresh RandomizedSet instance for each test."""
    return RandomizedSet()

def test_initialization(randomized_set):
    """Test that the RandomizedSet initializes correctly with empty lists/dicts."""
    assert randomized_set.nums == []
    assert randomized_set.idxs == {}

def test_insert_new_element(randomized_set):
    """Test inserting a new element successfully."""
    result = randomized_set.insert(10)
    assert result is True
    assert randomized_set.nums == [10]
    assert randomized_set.idxs == {10: 0}

def test_insert_duplicate_element(randomized_set):
    """Test inserting an existing element returns False and state remains unchanged."""
    randomized_set.insert(10)
    initial_nums = list(randomized_set.nums)
    initial_idxs = dict(randomized_set.idxs)

    result = randomized_set.insert(10)
    assert result is False
    assert randomized_set.nums == initial_nums
    assert randomized_set.idxs == initial_idxs

def test_insert_multiple_unique_elements(randomized_set):
    """Test inserting multiple unique elements."""
    randomized_set.insert(1)
    randomized_set.insert(2)
    randomized_set.insert(3)

    assert randomized_set.nums == [1, 2, 3]
    assert randomized_set.idxs == {1: 0, 2: 1, 3: 2}

def test_remove_existing_element(randomized_set):
    """Test removing an element that is present."""
    randomized_set.insert(10)
    randomized_set.insert(20)
    
    # State before removal: nums=[10, 20], idxs={10: 0, 20: 1}
    result = randomized_set.remove(10)
    
    assert result is True
    assert randomized_set.nums == [20]
    assert randomized_set.idxs == {20: 0}

def test_remove_non_existing_element(randomized_set):
    """Test removing an element that is not present returns False and state remains unchanged."""
    randomized_set.insert(10)
    initial_nums = list(randomized_set.nums)
    initial_idxs = dict(randomized_set.idxs)

    result = randomized_set.remove(99)
    
    assert result is False
    assert randomized_set.nums == initial_nums
    assert randomized_set.idxs == initial_idxs

def test_remove_last_element(randomized_set):
    """Test removing the last element, ensuring index swapping logic works."""
    randomized_set.insert(10)
    randomized_set.insert(20)
    
    # State before removal: nums=[10, 20], idxs={10: 0, 20: 1}
    result = randomized_set.remove(20)
    
    assert result is True
    assert randomized_set.nums == [10]
    assert randomized_set.idxs == {10: 0}

def test_remove_element_in_middle_and_reordering(randomized_set):
    """Test removing an element from the middle and verifying the swap mechanism."""
    randomized_set.insert(10)
    randomized_set.insert(20)
    randomized_set.insert(30)
    
    # State before removal: nums=[10, 20, 30], idxs={10: 0, 20: 1, 30: 2}
    result = randomized_set.remove(20)
    
    assert result is True
    # 20 (at index 1) is replaced by 30 (at index 2). 30's index is updated to 1. List pops 30.
    # Wait, tracing the code:
    # idx=1, last=30.
    # self.nums[1] (20) = 30
    # self.idxs[2] (30) = 1
    # self.nums

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import RandomizedSet

def test_initialization():
    """Test that the RandomizedSet initializes with empty lists and dictionaries."""
    rs = RandomizedSet()
    assert rs.nums == []
    assert rs.idxs == {}

def test_insert_new_element():
    """Test inserting a new element successfully, checking if it's added to nums and idxs."""
    rs = RandomizedSet()
    result = rs.insert(10)
    assert result is True
    assert rs.nums == [10]
    assert rs.idxs == {10: 0}

def test_insert_duplicate_element():
    """Test inserting an element that already exists, ensuring the set remains unchanged."""
    rs = RandomizedSet()
    rs.insert(10)
    result = rs.insert(10)
    assert result is False
    assert rs.nums == [10]
    assert rs.idxs == {10: 0}

def test_insert_multiple_unique_elements():
    """Test inserting several unique elements sequentially."""
    rs = RandomizedSet()
    assert rs.insert(1) is True
    assert rs.insert(2) is True
    assert rs.insert(3) is True
    assert rs.nums == [1, 2, 3]
    assert rs.idxs == {1: 0, 2: 1, 3: 2}

def test_remove_existing_element():
    """Test removing an element that exists in the middle of the list."""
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
    rs = RandomizedSet()
    rs.insert(10)
    result = rs.remove(99)
    assert result is False
    assert rs.nums == [10]
    assert rs.idxs == {10: 0}

def test_remove_last_element():
    """Test removing the last element in the set."""
    rs = RandomizedSet()
    rs.insert(10)
    rs.insert(20)
    
    # Remove 20 (which is currently the last element)
    result = rs.remove(20)
    assert result is True
    assert rs.nums == [10]
    assert rs.idxs == {10: 0}

def test_remove_element_in_middle():
    """Test removing an element from the middle of the list, ensuring correct index swapping."""
    rs = RandomizedSet()
    rs.insert(10)
    rs.insert(20)
    rs.insert(30)
    
    # Remove 20 (middle element)
    result = rs.remove(20)
    assert result is True
    assert rs.nums == [10, 30]
    assert rs.idxs == {10: 0, 30: 1}

def test_get_random_element():
    """Test get_random when the set is not empty, ensuring it returns an element currently in the set."""
    rs = RandomizedSet()
    rs.insert(100)
    rs.insert(200)
    rs.insert(300)
    
    # Since get_random is non-deterministic, we test that the returned value is one of the inserted values.
    # We run it multiple times to increase confidence, though we can't assert the exact value.
    
    results = set()
    for _ in range(100):
        results.add(rs.get_random())
        
    assert rs.get_random() in {100, 200, 300}