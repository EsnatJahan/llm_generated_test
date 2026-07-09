import pytest
from source_module import has_alternative_bit, has_alternative_bit_fast

def test_has_alternative_bit_example_5():
    """Test has_alternative_bit with input 5 (binary 101), expected True."""
    assert has_alternative_bit(5) is True

def test_has_alternative_bit_example_7():
    """Test has_alternative_bit with input 7 (binary 111), expected False."""
    assert has_alternative_bit(7) is False

def test_has_alternative_bit_example_11():
    """Test has_alternative_bit with input 11 (binary 1011), expected False."""
    assert has_alternative_bit(11) is False

def test_has_alternative_bit_example_10():
    """Test has_alternative_bit with input 10 (binary 1010), expected True."""
    assert has_alternative_bit(10) is True

def test_has_alternative_bit_zero():
    """Test has_alternative_bit with input 0 (binary 0), expected True (loop condition n=0 immediately returns True)."""
    assert has_alternative_bit(0) is True

def test_has_alternative_bit_power_of_two():
    """Test has_alternative_bit with powers of two (e.g., 8, binary 1000), expected False."""
    # 8 is 1000. First bit 1, second bit 0. Alternating fails at the next step if we consider implicit leading zeros,
    # but based on the loop logic:
    # n=8 (1000). first_bit=0. n>>1=4. second_bit=0. 0^0=0. Fails?
    # Let's trace 8:
    # 1. n=8 (1000). first_bit = 0. n>>1=4. second_bit = 0. 0 ^ 0 = 0. Returns False.
    assert has_alternative_bit(8) is False

def test_has_alternative_bit_single_bit():
    """Test has_alternative_bit with single bit (e.g., 1, binary 1), expected True."""
    # Trace 1:
    # 1. n=1. first_bit = 1. n>>1=0. Returns True.
    assert has_alternative_bit(1) is True

def test_has_alternative_bit_even_number():
    """Test has_alternative_bit with an even number that should alternate (e.g., 10, binary 1010), expected True."""
    assert has_alternative_bit(10) is True

def test_has_alternative_bit_odd_number_alternating():
    """Test has_alternative_bit with an odd number that should alternate (e.g., 5, binary 101), expected True."""
    assert has_alternative_bit(5) is True

def test_has_alternative_bit_large_alternating():
    """Test has_alternative_bit with a larger number known to alternate (e.g., 10, 1010)."""
    assert has_alternative_bit(10) is True

def test_has_alternative_bit_large_non_alternating():
    """Test has_alternative_bit with a larger number known not to alternate (e.g., 15, binary 1111)."""
    # 15 is 1111. Fails immediately (1^1 = 0).
    assert has_alternative_bit(15) is False

def test_has_alternative_bit_fast_example_5():
    """Test has_alternative_bit_fast with input 5, expected True."""
    assert has_alternative_bit_fast(5) is True

def test_has_alternative_bit_fast_example_7():
    """Test has_alternative_bit_fast with input 7, expected False."""
    assert has_alternative_bit_fast(7) is False

def test_has_alternative_bit_fast_example_10():
    """Test has_alternative_bit_fast with input 10, expected True."""
    assert has_alternative_bit_fast(10) is True