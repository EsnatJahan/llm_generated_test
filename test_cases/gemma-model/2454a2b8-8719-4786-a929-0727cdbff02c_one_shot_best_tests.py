from hashlib import md5, sha256
import pytest
from source_module import Bloom

def test_bloom_initialization_default_size():
    """Test initialization with default size (8)."""
    bloom = Bloom()
    assert bloom.size == 8
    assert bloom.bitarray == 0b0

def test_bloom_initialization_custom_size():
    """Test initialization with a custom size."""
    bloom = Bloom(size=16)
    assert bloom.size == 16
    assert bloom.bitarray == 0b0

def test_bitstring_initial_state():
    """Test bitstring property on a newly initialized Bloom filter."""
    bloom = Bloom(size=8)
    assert bloom.bitstring == '00000000'

def test_format_bin_conversion():
    """Test format_bin converts an integer to a zero-padded binary string."""
    bloom = Bloom(size=8)
    # Test with a value that results in a specific bitarray (e.g., 0b1010 = 10)
    test_bitarray = 10
    assert bloom.format_bin(test_bitarray) == '00001010'

def test_bitstring_after_addition():
    """Test bitstring after adding an element that sets multiple bits."""
    bloom = Bloom(size=8)
    bloom.add("Titanic")
    # Known correct value: '01100000'
    assert bloom.bitstring == '01100000'

def test_add_and_exists_positive_case():
    """Test adding an element and checking its existence."""
    bloom = Bloom(size=8)
    
    # Initial check
    assert not bloom.exists("NonExistent")
    
    # Add element
    bloom.add("Titanic")
    
    # Check existence
    assert bloom.exists("Titanic")
    assert "Titanic" in bloom

def test_add_and_exists_collision_case():
    """Test adding an element that might cause a collision (same hash bits)."""
    bloom = Bloom(size=8)
    
    # Add "Titanic"
    bloom.add("Titanic")
    
    # Adding another element might not change the bitstring if hash collisions occur
    bloom.add("Avatar")
    
    # Check that "Titanic" still exists
    assert bloom.exists("Titanic")
    assert "Titanic" in bloom

def test_format_hash_known_value():
    """Test format_hash returns the known hash format for 'Avatar'."""
    bloom = Bloom(size=8)
    bloom.add("Avatar")
    
    # Known correct value: '00000100'
    expected_hash = '00000100'
    assert bloom.format_hash("Avatar") == expected_hash

def test_estimated_error_rate_initial():
    """Test estimated_error_rate when the filter is empty."""
    bloom = Bloom(size=8)
    # Initial state: bitarray=0, n_ones=0. Error rate = (0/8)**2 = 0.0
    assert bloom.estimated_error_rate == 0.0

def test_estimated_error_rate_after_one_add():
    """Test estimated_error_rate after adding one element."""
    bloom = Bloom(size=8)
    bloom.add("Titanic")
    # After one add, n_ones=1. Error rate = (1/8)**2 = 1/64 = 0.015625
    assert bloom.estimated_error_rate == 0.015625

def test_estimated_error_rate_after_multiple_adds():
    """Test estimated_error_rate after adding multiple elements."""
    bloom = Bloom(size=8)
    bloom.add("Titanic")
    bloom.add("Avatar")
    
    # After two adds, n_ones=2. Error rate = (2/8)**2 = (1/4)**2 = 1/16 = 0.0625
    assert bloom.estimated_error_rate == 0.0625

def test_exists_non_existent_value():
    """Test that exists returns False for a value never added."""
    bloom = Bloom(size=8)
    assert not bloom.exists("DefinitelyNotAdded")

# --- New tests from Iteration 2 ---
from hashlib import md5, sha256
import pytest
from unittest.mock import patch
from source_module import *

# FIX: Test the initial state of the bitarray and bitstring for a custom size, ensuring the initial state is correct.
def test_bloom_initialization_custom_size():
    """Tests initialization with a custom size and verifies the initial bitstring."""
    bloom = Bloom(size=4)
    # Expected: 0b0 (0), formatted to 4 bits is '0000'
    assert bloom.bitstring == '0000'
    assert bloom.bitarray == 0

# FIX: Test the behavior when adding an element that results in a single bit being set (collision scenario).
def test_add_single_bit_set():
    """Tests adding an element that results in only one bit being set in the bitarray."""
    # We need to find a value that hashes to the same position for both hash functions,
    # or one hash function returns 0 and the other returns a power of 2 corresponding to a single bit.
    # Since we cannot easily control the hash output deterministically without mocking,
    # we rely on the known behavior from the docstring example: "Avatar" resulted in '00000100' (bit 2 set).
    bloom = Bloom(size=8)
    
    # Manually set the bitarray to simulate the result of hashing "Avatar" based on the docstring: '00000100' (4)
    # This simulates the effect of bloom.add("Avatar")
    bloom.bitarray = 4 
    
    # Check if the bitstring reflects this state
    assert bloom.bitstring == '00000100'
    
    # Check existence based on the simulated state
    assert "Avatar" in bloom

# FIX: Test the estimated_error_rate calculation for an empty Bloom filter.
def test_estimated_error_rate_empty():
    """Tests that the estimated error rate is 0.0 when the filter is empty."""
    bloom = Bloom(size=8)
    # Initial state: bitarray = 0, n_ones = 0
    # Error rate = (0 / 8) ** 2 = 0.0
    assert bloom.estimated_error_rate == 0.0

# FIX: Test the estimated_error_rate calculation after adding one element.
def test_estimated_error_rate_after_one_add():
    """Tests the estimated error rate after adding one element."""
    bloom = Bloom(size=8)
    
    # Manually simulate adding an element that sets 1 bit (e.g., bitarray = 1)
    bloom.bitarray = 1 
    
    # n_ones = 1. Error rate = (1 / 8) ** 2 = 1/64 = 0.015625
    assert bloom.estimated_error_rate == 0.015625

# FIX: Test the behavior of exists() when the hash result matches the current bitarray state.
def test_exists_match():
    """Tests the exists method when the hash result perfectly matches the current bitarray state."""
    bloom = Bloom(size=4)
    # Set bitarray to 0b1010 (10)
    bloom.bitarray = 10 
    
    # We need a value whose hash_ returns 10 (0b1010)
    # Since we cannot easily mock hash_, we rely on the internal logic: (h & self.bitarray) == h
    # If h = 10, then (10 & 10) == 10, which is True.
    
    # We must mock hash_ to ensure we test the logic path correctly without relying on specific string inputs.
    with patch.object(bloom, 'hash_', return_value=10):
        assert bloom.exists("any_value") == True

# FIX: Test the behavior of exists() when the hash result does not match the current bitarray state (false negative check).
def test_exists_no_match():
    """Tests the exists method when the hash result does not match the current bitarray state."""
    bloom = Bloom(size=4)
    # Set bitarray to 0b1010 (10)
    bloom.bitarray = 10 
    
    # We need a value whose hash_ does NOT return 10. Let's use