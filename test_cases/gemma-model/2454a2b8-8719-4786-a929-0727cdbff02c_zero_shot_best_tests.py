from hashlib import md5, sha256
import pytest
from source_module import *

def test_initialization_default_size():
    """Test initialization with default size (8)."""
    bloom = Bloom()
    assert bloom.size == 8
    assert bloom.bitarray == 0b0

def test_initialization_custom_size():
    """Test initialization with a custom size."""
    bloom = Bloom(size=16)
    assert bloom.size == 16
    assert bloom.bitarray == 0b0

def test_bitstring_initial_state():
    """Test that the initial bitstring is all zeros."""
    bloom = Bloom(size=8)
    assert bloom.bitstring == '00000000'

def test_format_bin_conversion():
    """Test format_bin converts an integer to a zero-padded binary string."""
    bloom = Bloom(size=8)
    # Test with a value that results in a short binary string
    assert bloom.format_bin(0b101) == '00000101'
    # Test with a value that fills the size
    assert bloom.format_bin(0b11111111) == '11111111'
    # Test with a value that is zero
    assert bloom.format_bin(0) == '00000000'

def test_bitstring_after_add_one_element():
    """Test bitstring after adding one element ('Titanic')."""
    bloom = Bloom(size=8)
    bloom.add("Titanic")
    # Known correct value: '01100000'
    assert bloom.bitstring == '01100000'

def test_add_sets_bits_correctly():
    """Test that adding an element correctly sets the bits based on hash."""
    bloom = Bloom(size=8)
    bloom.add("Titanic")
    # After "Titanic" (hash results in bits set), bitarray should be non-zero
    assert bloom.bitarray != 0b0

def test_exists_after_addition():
    """Test that an added element exists in the Bloom filter."""
    bloom = Bloom(size=8)
    value_to_add = "TestValue1"
    bloom.add(value_to_add)
    assert bloom.exists(value_to_add) is True

def test_exists_for_non_added_element():
    """Test that a non-added element returns False."""
    bloom = Bloom(size=8)
    bloom.add("Titanic")
    assert bloom.exists("NonExistent") is False

def test_contains_operator_for_added_element():
    """Test the __contains__ method for an element that was added."""
    bloom = Bloom(size=8)
    value_to_add = "AddedItem"
    bloom.add(value_to_add)
    assert value_to_add in bloom is True

def test_contains_operator_for_non_added_element():
    """Test the __contains__ method for an element that was not added."""
    bloom = Bloom(size=8)
    bloom.add("Titanic")
    assert "NonExistent" in bloom is False

def test_hash_function_consistency():
    """Test that hash_ function returns the same value for the same input."""
    bloom = Bloom(size=8)
    value = "TestHash"
    hash1 = bloom.hash_(value)
    hash2 = bloom.hash_(value)
    assert hash1 == hash2

def test_format_hash_consistency():
    """Test that format_hash returns the same string for the same input."""
    bloom = Bloom(size=8)
    value = "Avatar"
    hash_str1 = bloom.format_hash(value)
    hash_str2 = bloom.format_hash(value)
    assert hash_str1 == hash_str2

def test_format_hash_specific_value():
    """Test format_hash returns the known correct hash format for 'Avatar'."""
    bloom = Bloom(size=8)
    expected_hash_format = '00000100'
    assert bloom.format_hash("Avatar") == expected_hash_format

def test_estimated_error_rate_initial():
    """Test the estimated error rate when the filter is empty."""
    bloom

# --- New tests from Iteration 2 ---
from hashlib import md5, sha256
import pytest
from unittest.mock import patch
from source_module import *

@pytest.fixture
def bloom_default():
    """Fixture for a Bloom filter initialized with default size=8."""
    return Bloom()

@pytest.fixture
def bloom_custom():
    """Fixture for a Bloom filter initialized with a custom size."""
    return Bloom(size=16)

def test_add_sets_bits_correctly(bloom_default):
    """
    Test that adding an element correctly sets the corresponding bits in the bitarray.
    This verifies the core logic of Bloom.add() and the bitwise OR operation.
    """
    # Setup: Initial state is 0b0 (0)
    
    # Test 1: Add "Titanic"
    bloom_default.add("Titanic")
    
    # We need to trace the hash to know what bits should be set.
    # Since we cannot easily trace the exact hash output without running the code,
    # we rely on the documented behavior that adding an element sets bits.
    # We will check the resulting bitstring length and state change.
    
    # Based on doctests: bloom.add("Titanic") -> bitstring '01100000' (if size=8)
    assert bloom_default.bitstring == '01100000'

    # Test 2: Add another element to ensure bits are cumulative (OR operation)
    bloom_default.add("Avatar")
    
    # Based on doctests: bloom.add("Avatar") -> bitstring '01100100' (if size=8)
    assert bloom_default.bitstring == '01100100'

def test_exists_after_addition(bloom_default):
    """
    Test that an element added to the filter can be correctly identified as existing.
    This checks the logic within exists() and __contains__.
    """
    value_to_add = "TestValue"
    bloom_default.add(value_to_add)
    
    # Check if the added value exists
    assert value_to_add in bloom_default

def test_exists_for_non_added_element(bloom_default):
    """
    Test that an element not added to the filter correctly returns False.
    This verifies the logic within exists() for non-members.
    """
    non_existent_value = "NonExistentFilm"
    # Ensure it doesn't exist initially (it shouldn't)
    assert non_existent_value not in bloom_default

    # Check if the non-existent value returns False
    assert non_existent_value not in bloom_default

def test_format_hash_output(bloom_default):
    """
    Test that format_hash returns a correctly zero-padded binary string of the correct size.
    This verifies format_hash and format_bin logic.
    """
    value = "Avatar"
    # Known correct hash for "Avatar" is '00000100' for size=8
    expected_hash_str = '00000100'
    
    result = bloom_default.format_hash(value)
    assert result == expected_hash_str

def test_estimated_error_rate_after_add(bloom_default):
    """
    Test that the estimated_error_rate updates correctly after adding an element.
    This verifies the property calculation based on the number of set bits.
    """
    # Initial state: 0 ones, error rate should be 0.0
    assert bloom_default.estimated_error_rate == 0.0

    # Add one element
    bloom_default.add("Test")
    
    # For size=8, 1 one set. Error rate = (1/8) ** 2 = 1/64 = 0.015625
    expected_rate = (1 / 8) ** len(HASH_FUNCTIONS)
    assert bloom_default.estimated_error_rate == pytest.approx(expected_rate)

def test_estimated_error_rate_after_multiple_adds(bloom_default):
    """
    Test that the estimated_error_rate updates correctly after multiple additions,
    verifying the calculation based on the total number of set bits.
    """
    # Add two elements
    bloom_default.add("A")
    bloom_default.add("B")
    
    # For size=