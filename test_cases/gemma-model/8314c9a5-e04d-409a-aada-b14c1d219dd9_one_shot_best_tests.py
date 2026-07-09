from collections.abc import Iterator, MutableMapping
from dataclasses import dataclass
from typing import TypeVar
import pytest
from source_module import HashMap, _Item, _DeletedItem

class TestHashMapInitialization:
    """Tests for the HashMap __init__ method and related initial states."""

    def test_initialization_defaults(self):
        """Tests initialization with default parameters."""
        hm = HashMap()
        assert len(hm._buckets) == 8
        assert hm._initial_block_size == 8
        assert hm._capacity_factor == 0.75
        assert hm._len == 0

    def test_initialization_custom_params(self):
        """Tests initialization with custom block size and capacity factor."""
        hm = HashMap(initial_block_size=10, capacity_factor=0.5)
        assert len(hm._buckets) == 10
        assert hm._initial_block_size == 10
        assert hm._capacity_factor == 0.5

    def test_initialization_invalid_capacity_factor(self):
        """Tests that initialization raises an AssertionError for invalid capacity factor."""
        with pytest.raises(AssertionError):
            HashMap(capacity_factor=1.0)
        with pytest.raises(AssertionError):
            HashMap(capacity_factor=0.0)

    def test_initial_state(self):
        """Tests the initial state of an empty HashMap."""
        hm = HashMap(capacity_factor=0.5)
        assert len(hm._buckets) > 0
        assert hm._len == 0

class TestHashMapInternalMethods:
    """Tests for internal methods like index calculation, fullness checks, and resizing."""

    def test_get_bucket_index(self):
        """Tests _get_bucket_index for various keys."""
        hm = HashMap(capacity_factor=1.0) # Use capacity_factor=1.0 for predictable modulo behavior if needed, though it should be < 1.0
        
        # Since hash() is implementation-dependent, we test deterministically based on known behavior or structure.
        # For testing hash-based functions, we rely on the fact that it must return a value in [0, len(buckets) - 1]
        
        # Test with simple integer keys
        key1 = 1
        index1 = hm._get_bucket_index(key1)
        assert 0 <= index1 < len(hm._buckets)

        key2 = 100
        index2 = hm._get_bucket_index(key2)
        assert 0 <= index2 < len(hm._buckets)
        
        # Test with float keys (as per doctest inference)
        key3 = 1.5
        index3 = hm._get_bucket_index(key3)
        assert 0 <= index3 < len(hm._buckets)

    def test_get_next_ind_linear_addressing(self):
        """Tests _get_next_ind for linear probing wrap-around."""
        hm = HashMap(5) # len(_buckets) = 5
        
        # Test case from doctest: HashMap(5)._get_next_ind(3) -> 4
        assert hm._get_next_ind(3) == 4
        
        # Test case from doctest: HashMap(5)._get_next_ind(5) -> 1
        assert hm._get_next_ind(5) == 1
        
        # Test case from doctest: HashMap(5)._get_next_ind(6) -> 2
        assert hm._get_next_ind(6) == 2
        
        # Test case from doctest: HashMap(5)._get_next_ind(9) -> 0
        assert hm._get_next_ind(9) == 0

    def test_is_full_resize_trigger(self):
        """Tests _is_full when capacity factor leads to fullness."""
        # HashMap(2) -> len=2, factor=0.75. Limit = 2 * 0.75 = 1.5. len(hm)=2. 2 >= int(1.5) -> True
        hm_full = HashMap(2)
        assert hm_full._is_full() is True

        # HashMap(2) -> len=2, factor=0.75. Limit = 1.5. len(hm)=0. 0 >= int(1.5) -> False
        hm_empty = HashMap(2)
        assert hm_empty._is_full() is False

# --- New tests from Iteration 2 ---
from collections.abc import Iterator, MutableMapping
from dataclasses import dataclass
from typing import TypeVar
import pytest
from unittest.mock import patch
from source_module import HashMap, _Item, _DeletedItem

@pytest.fixture
def simple_hashmap():
    """Fixture for a standard HashMap instance with default settings."""
    return HashMap(initial_block_size=5)

@pytest.fixture
def small_hashmap():
    """Fixture for a HashMap with a small initial block size."""
    return HashMap(initial_block_size=2)

def test_get_bucket_index_basic(simple_hashmap):
    """Test _get_bucket_index for a simple key."""
    # FIX: Ensure basic bucket indexing works as expected based on hash % size.
    # Since hash() is non-deterministic, we test with keys that might map predictably
    # or rely on the structure of the test case if possible.
    # We rely on the doctest logic: hash(key) % len(self._buckets)
    # For HashMap(5), len(_buckets) is 5.
    key = 1
    index = simple_hashmap._get_bucket_index(key)
    assert 0 <= index < 5

def test_get_next_ind_linear_addressing(simple_hashmap):
    """Test _get_next_ind for linear probing wrap-around."""
    # FIX: Test the specific doctest cases provided in the source code documentation.
    assert simple_hashmap._get_next_ind(3) == 4
    assert simple_hashmap._get_next_ind(5) == 1
    assert simple_hashmap._get_next_ind(6) == 2
    assert simple_hashmap._get_next_ind(9) == 0

def test_is_full_behavior(simple_hashmap):
    """Test _is_full when capacity factor leads to full state."""
    # FIX: Test the doctest case where adding two items fills the capacity based on capacity_factor=0.75
    hm = HashMap(2)
    hm._add_item(1, 10)
    hm._add_item(2, 20)
    assert hm._is_full() is True

    # FIX: Test the case where HashMap(2) is initialized, which should be False.
    hm_empty = HashMap(2)
    assert hm_empty._is_full() is False

def test_is_sparse_behavior(simple_hashmap):
    """Test _is_sparse behavior based on bucket size and load."""
    # FIX: Test the condition where bucket size is small (<= initial_block_size)
    hm_small = HashMap(initial_block_size=5)
    assert hm_small._is_sparse() is False

    # FIX: Test the condition where bucket size is large and load is low enough.
    # We need to manually manipulate state or rely on the logic path.
    # Since _is_sparse depends on len(self) and len(self._buckets), we simulate a sparse state.
    hm_large = HashMap(initial_block_size=100)
    # If len(hm) is 0, it should be sparse if len(_buckets) > initial_block_size
    assert hm_large._is_sparse() is True

    # If we fill it up, it should become not sparse
    hm_large._add_item(1, 10)
    assert hm_large._is_sparse() is False

def test_resize_down_logic(simple_hashmap):
    """Test the logic flow for resizing down when the map becomes sparse."""
    # FIX: This test covers the complex sequence described in the doctest for resize down.
    # Setup: resize up to ensure we have enough items and buckets.
    hm = HashMap(initial_block_size=100, capacity_factor=0.75)
    
    # Fill up to 75 items (75 items in 100 buckets, capacity_factor=0.75 means limit is 75)
    for i in range(75):
        hm[i] = i
    assert len(hm._buckets) == 100
    
    # Add one more item to trigger resize up (len becomes 76, limit is 75, so it should resize up)
    hm[75] = 75
    assert len(hm._buckets) == 200 # Should have resized up

    # Resize down: Delete items to make it sparse enough to trigger _size_