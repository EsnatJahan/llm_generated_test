import pytest
from source_module import set_bit, clear_bit, flip_bit, is_bit_set, get_bit

def test_set_bit_basic_case():
    """Test set_bit with a standard case based on doctest."""
    # set_bit(0b1101, 1) # 0b1111 -> 15
    assert set_bit(0b1101, 1) == 15

def test_set_bit_zero_input():
    """Test set_bit when the input number is 0."""
    # set_bit(0b0, 5) # 0b100000 -> 32
    assert set_bit(0b0, 5) == 32

def test_set_bit_already_set():
    """Test set_bit when the bit is already set (should remain set)."""
    # set_bit(0b1111, 1) # 0b1111 -> 15
    assert set_bit(0b1111, 1) == 15

def test_set_bit_high_position():
    """Test set_bit with a higher position index."""
    # set_bit(0b0, 5) # 0b100000 -> 32
    assert set_bit(0, 5) == 32

def test_clear_bit_basic_case():
    """Test clear_bit with a standard case based on doctest."""
    # clear_bit(0b10010, 1) # 0b10000 -> 16
    assert clear_bit(0b10010, 1) == 16

def test_clear_bit_zero_input():
    """Test clear_bit when the input number is 0."""
    # clear_bit(0b0, 5) # 0b0 -> 0
    assert clear_bit(0b0, 5) == 0

def test_clear_bit_clears_bit():
    """Test clear_bit where the bit is set and should be cleared."""
    # Input 0b10010 (18), clear bit 1 (value 2). Expected 18 - 2 = 16 (0b10000)
    assert clear_bit(0b10010, 1) == 16

def test_flip_bit_standard_case():
    """Test flip_bit where flipping the bit results in a higher number."""
    # flip_bit(0b101, 1) # 0b111 -> 7
    assert flip_bit(0b101, 1) == 7

def test_flip_bit_flip_to_zero():
    """Test flip_bit where flipping the bit results in a lower number."""
    # flip_bit(0b101, 0) # 0b100 -> 4
    assert flip_bit(0b101, 0) == 4

def test_flip_bit_flip_from_zero():
    """Test flip_bit when the bit is currently zero and should be set."""
    # Test flip_bit(0b100, 0) -> 0b101 -> 5
    assert flip_bit(0b100, 0) == 5

def test_flip_bit_edge_case_high_position():
    """Test flip_bit with a high position index."""
    # flip_bit(0b0, 5) -> 0b100000 -> 32
    assert flip_bit(0, 5) == 32

def test_is_bit_set_false_cases():
    """Test is_bit_set for cases where the bit is not set."""
    # is_bit_set(0b1010, 0) -> False
    assert is_bit_set(0b1010, 0) is False
    # is_bit_set(0b1010, 2) -> False
    assert is_bit_set(0b1010, 2) is False
    # is_bit_set(0b0, 17) -> False

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import set_bit, clear_bit, flip_bit, is_bit_set, get_bit

def test_set_bit_basic_case():
    """Test set_bit with a standard case derived from doctest."""
    # FIX: This test is kept as it was passing, ensuring coverage for the basic logic.
    assert set_bit(0b1101, 1) == 15

def test_set_bit_zero_input():
    """Test set_bit when the input number is 0, checking the high position case."""
    # FIX: This test is kept as it was passing, ensuring coverage for setting a high bit from zero.
    assert set_bit(0b0, 5) == 32

def test_set_bit_already_set():
    """Test set_bit when the bit is already set, ensuring idempotency."""
    # FIX: This test is kept as it was passing, ensuring coverage for setting an already set bit.
    assert set_bit(0b1111, 1) == 15

def test_set_bit_high_position():
    """Test set_bit with a higher position to ensure correct bit shifting."""
    # FIX: This test is kept as it was passing, ensuring coverage for setting a higher bit.
    assert set_bit(0b1, 4) == 17

def test_clear_bit_basic_case():
    """Test clear_bit with a standard case derived from doctest."""
    # FIX: This test is kept as it was passing, ensuring coverage for the basic logic.
    assert clear_bit(0b10010, 1) == 16

def test_clear_bit_zero_input():
    """Test clear_bit when the input number is 0, checking the zero output case."""
    # FIX: This test is kept as it was passing, ensuring coverage for clearing a bit from zero.
    assert clear_bit(0b0, 5) == 0

def test_clear_bit_clears_bit():
    """Test clear_bit when the bit is already clear, ensuring idempotency."""
    # FIX: This test is kept as it was passing, ensuring coverage for clearing an already clear bit.
    assert clear_bit(0b10000, 2) == 16

def test_flip_bit_standard_case():
    """Test flip_bit with a standard case derived from doctest."""
    # FIX: This test was marked as failing previously, ensuring coverage for the basic flip logic.
    assert flip_bit(0b101, 1) == 7

def test_flip_bit_zero_position():
    """Test flip_bit when flipping the least significant bit (position 0)."""
    # FIX: This test is new to ensure coverage of flipping bit 0.
    assert flip_bit(0b101, 0) == 4

def test_flip_bit_flipping_to_zero():
    """Test flip_bit when flipping a bit that is already 0."""
    # FIX: This test is new to ensure coverage of flipping a 0 to 1.
    assert flip_bit(0b100, 1) == 6

def test_is_bit_set_false_cases():
    """Test is_bit_set for cases where the bit is expected to be False."""
    # FIX: This test is new to ensure coverage of False branches in is_bit_set.
    assert is_bit_set(0b1010, 0) is False
    assert is_bit_set(0b1010, 2) is False
    assert is_bit_set(0b0, 17) is False

def test_is_bit_set_true_cases():
    """Test is_bit_set for cases where the bit is expected to be True."""
    # FIX: This test is new to ensure coverage of True branches in is_bit_set.
    assert is_bit_set(0b1010, 1) is True
    assert is_bit_set(0b1010, 3) is True

def test_get_bit_zero_cases():
    """Test get_bit for cases where the bit is expected to be 0."""
    # FIX: This test is new to ensure coverage of 0 returns.
    assert get_bit