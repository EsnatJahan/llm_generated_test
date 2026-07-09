from collections.abc import Iterator, MutableMapping
from dataclasses import dataclass
from typing import TypeVar
import pytest
from source_module import HashMap, _Item, _DeletedItem

class TestHashMapInitialization:
    """Tests for the HashMap __init__ method and initial state."""

    def test_initialization_defaults(self):
        """Tests initialization with default parameters."""
        hm = HashMap()
        assert len(hm._buckets) == 8
        assert hm._capacity_factor == 0.75
        assert hm._len == 0

    def test_initialization_custom_params(self):
        """Tests initialization with custom block size and capacity factor."""
        hm = HashMap(initial_block_size=10, capacity_factor=0.5)
        assert len(hm._buckets) == 10
        assert hm._capacity_factor == 0.5

    def test_initialization_invalid_capacity_factor(self):
        """Tests that initialization raises an AssertionError for invalid capacity factor."""
        with pytest.raises(AssertionError):
            HashMap(capacity_factor=1.0)
        with pytest.raises(AssertionError):
            HashMap(capacity_factor=0.0)

class TestHashMapBucketOperations:
    """Tests for internal bucket indexing and manipulation methods."""

    def test_get_bucket_index(self):
        """Tests _get_bucket_index for various keys and bucket sizes."""
        hm = HashMap(capacity_factor=1.0) # Capacity factor doesn't affect index calculation
        
        # Test with a simple integer key
        key1 = 1
        index1 = hm._get_bucket_index(key1)
        assert 0 <= index1 < len(hm._buckets)

        # Test with a key that hashes differently (assuming standard hash behavior)
        key2 = 100
        index2 = hm._get_bucket_index(key2)
        assert 0 <= index2 < len(hm._buckets)

    def test_get_next_ind_linear_progression(self):
        """Tests _get_next_ind for linear probing sequence."""
        hm = HashMap(5) # len(_buckets) = 5

        # Test case from doctest: _get_next_ind(3) -> 4
        assert hm._get_next_ind(3) == 4

        # Test case from doctest: _get_next_ind(5) -> 1
        assert hm._get_next_ind(5) == 1

        # Test case from doctest: _get_next_ind(6) -> 2
        assert hm._get_next_ind(6) == 2

        # Test case from doctest: _get_next_ind(9) -> 0
        assert hm._get_next_ind(9) == 0

        # Test wrap around (last index + 1) % size
        assert hm._get_next_ind(4) == 0

class TestHashMapTrySet:
    """Tests for the _try_set method."""

    def test_try_set_empty_bucket(self):
        """Tests setting an item into an empty bucket."""
        hm = HashMap(capacity_factor=1.0)
        # Assuming hash(1) % N results in an empty bucket initially
        result = hm._try_set(0, 1, 10)
        assert result is True
        assert hm._len == 1
        assert hm._buckets[0].key == 1
        assert hm._buckets[0].val == 10

    def test_try_set_existing_key_update(self):
        """Tests updating the value when the key already exists."""
        hm = HashMap(capacity_factor=1.0)
        hm._try_set(0, 1, 10) # Insert initial item
        
        result = hm._try_set(0, 1, 20) # Update value
        assert result is True
        assert hm._len == 1
        assert hm._buckets[0].val == 20

    def test_try_set_collision_miss(self):
        """Tests failing to set when the bucket is occupied by a different key."""
        hm = HashMap(capacity_factor=1.0)
        hm._try_set(0, 1, 10) # Occupy bucket 0 with key 1
        
        # Try to insert key 2 into bucket 0
        result = hm._try_set(0, 2, 20)

# --- New tests from Iteration 2 ---
from collections.abc import Iterator, MutableMapping
from dataclasses import dataclass
from typing import TypeVar
import pytest
from unittest.mock import patch
from source_module import HashMap, _Item, _DeletedItem

@pytest.fixture
def basic_hashmap():
    """Fixture for a standard HashMap instance."""
    return HashMap(initial_block_size=5)

def test_get_bucket_index_basic(basic_hashmap):
    """Test _get_bucket_index for a simple key."""
    # FIX: Ensure _get_bucket_index works correctly based on hash % len(_buckets)
    key = 1
    expected_index = hash(key) % len(basic_hashmap._buckets)
    assert basic_hashmap._get_bucket_index(key) == expected_index

def test_get_next_ind_linear_progression(basic_hashmap):
    """Test _get_next_ind based on doctests for linear progression."""
    # This test covers the documented behavior for _get_next_ind
    assert basic_hashmap._get_next_ind(3) == 4
    assert basic_hashmap._get_next_ind(5) == 1
    assert basic_hashmap._get_next_ind(6) == 2
    assert basic_hashmap._get_next_ind(9) == 0

def test_try_set_empty_bucket(basic_hashmap):
    """Test _try_set when the bucket is None (empty)."""
    # FIX: Test the path where stored is None and insertion occurs.
    assert basic_hashmap._try_set(0, 100, 10) is True
    assert basic_hashmap._buckets[0].key == 100
    assert basic_hashmap._len == 1

def test_try_set_existing(basic_hashmap):
    """Test _try_set when the key already exists (update)."""
    # FIX: Test the path where stored.key == key and value is updated.
    basic_hashmap._buckets[0] = _Item(1, 10)
    assert basic_hashmap._try_set(0, 1, 20) is True
    assert basic_hashmap._buckets[0].val == 20
    assert basic_hashmap._len == 1

def test_is_full_behavior(basic_hashmap):
    """Test _is_full when capacity is reached based on capacity_factor."""
    # FIX: Test the documented scenario where it becomes full.
    hm = HashMap(2)
    hm._add_item(1, 10)
    hm._add_item(2, 20)
    assert hm._is_full() is True

    hm_sparse = HashMap(2)
    assert not hm_sparse._is_full() is False

def test_is_sparse_behavior(basic_hashmap):
    """Test _is_sparse based on bucket size and capacity factor."""
    # FIX: Test the logic for _is_sparse, specifically when bucket size is small.
    hm_small = HashMap(initial_block_size=5)
    assert hm_small._is_sparse() is False

    # Setup for sparse check: need more buckets than initial_block_size
    hm_large = HashMap(initial_block_size=5, capacity_factor=0.75)
    # If len(hm) is 0, it should be sparse if len(hm) < limit/2
    assert hm_large._is_sparse() is True # len=0, limit = 5 * 0.75 / 2 = 1.875. 0 < 1.875 is True.

def test_resize_down_logic(basic_hashmap):
    """Test the logic flow for resizing down when sparse."""
    # FIX: Test the sequence of operations leading to resize down.
    hm = HashMap(initial_block_size=100, capacity_factor=0.75)
    # Setup: Fill up to trigger resize up
    for i in range(75):
        hm[i] = i
    hm[75] = 75 # This should trigger resize up (len becomes 200)
    assert len(hm._buckets) == 200

    # Action: Delete items to make it sparse enough for downsize
    del hm[75]
    del hm[74]
    # FIX: Assert that after deletions, the size should reflect the downsize logic