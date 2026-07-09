import pytest
from source_module import set_bit, clear_bit, flip_bit, is_bit_set, get_bit

def test_set_bit_known_cases():
    """Test set_bit against known correct values from documentation."""
    # set_bit(0b1101, 1) # 0b1111 -> 15
    assert set_bit(0b1101, 1) == 15
    # set_bit(0b0, 5) # 0b100000 -> 32
    assert set_bit(0b0, 5) == 32
    # set_bit(0b1111, 1) # 0b1111 -> 15
    assert set_bit(0b1111, 1) == 15

def test_set_bit_edge_cases():
    """Test set_bit with edge cases like setting a bit in 0 or high position."""
    # Setting bit 0 in 0
    assert set_bit(0, 0) == 1
    # Setting a high bit (e.g., position 30) in 0
    expected = 1 << 30
    assert set_bit(0, 30) == expected
    # Setting a bit that is already set (idempotency check)
    assert set_bit(0b1000, 3) == 0b1000

def test_clear_bit_known_cases():
    """Test clear_bit against known correct values from documentation."""
    # clear_bit(0b10010, 1) # 0b10000 -> 16
    assert clear_bit(0b10010, 1) == 16
    # clear_bit(0b0, 5) # 0b0 -> 0
    assert clear_bit(0b0, 5) == 0

def test_clear_bit_edge_cases():
    """Test clear_bit with edge cases like clearing a bit that is already 0 or high position."""
    # Clearing a bit that is already 0
    assert clear_bit(0b0, 2) == 0
    # Clearing a bit that is already 0 in a larger number
    assert clear_bit(0b10101, 0) == 0b10100 # 21 -> 20
    # Clearing a high bit (should result in 0 if the number was just that bit set)
    assert clear_bit(1 << 10, 10) == 0

def test_flip_bit_known_cases():
    """Test flip_bit against known correct values from documentation."""
    # flip_bit(0b101, 1) # 0b111 -> 7
    assert flip_bit(0b101, 1) == 7
    # flip_bit(0b101, 0) # 0b100 -> 4
    assert flip_bit(0b101, 0) == 4

def test_flip_bit_edge_cases():
    """Test flip_bit with edge cases like flipping a bit that is 0 or high position."""
    # Flipping a bit that is 0 (0b1000, position 0) -> 0b1001 (9)
    assert flip_bit(0b1000, 0) == 9
    # Flipping a high bit (e.g., position 30) in 0
    expected = 1 << 30
    assert flip_bit(0, 30) == expected
    # Flipping a bit that is already 1 (idempotency check)
    assert flip_bit(0b1111, 1) == 0b1110

def test_is_bit_set_known_cases():
    """Test is_bit_set against known correct values from documentation."""
    # is_bit_set(0b1010, 0) -> False
    assert is_bit_set(0b1010, 0) is False
    # is_bit_set(0b1010, 1) -> True