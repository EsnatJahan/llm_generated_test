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

def test_has_alternative_bit_edge_case_0():
    """Test has_alternative_bit with input 0 (binary 0), expected True (loop condition n=0 immediately returns True)."""
    assert has_alternative_bit(0) is True

def test_has_alternative_bit_edge_case_1():
    """Test has_alternative_bit with input 1 (binary 1), expected True."""
    # n=1: first_bit=1. n>>1 is 0. Enters else block, returns True.
    assert has_alternative_bit(1) is True

def test_has_alternative_bit_edge_case_2():
    """Test has_alternative_bit with input 2 (binary 10), expected True."""
    # n=2: first_bit=0. n>>1 is 1. second_bit=1. 0^1 is 1 (not 0). Continues. n=1.
    # n=1: first_bit=1. n>>1 is 0. Enters else block, returns True.
    assert has_alternative_bit(2) is True

def test_has_alternative_bit_edge_case_3():
    """Test has_alternative_bit with input 3 (binary 11), expected False."""
    # n=3: first_bit=1. n>>1 is 1. second_bit=1. 1^1 is 0. Returns False.
    assert has_alternative_bit(3) is False

def test_has_alternative_bit_larger_alternating():
    """Test has_alternative_bit with a larger number with alternating bits (e.g., 10101)."""
    # 21 (binary 10101)
    assert has_alternative_bit(21) is True

def test_has_alternative_bit_larger_non_alternating():
    """Test has_alternative_bit with a larger number that is not alternating (e.g., 10110)."""
    # 22 (binary 10110)
    assert has_alternative_bit(22) is False

def test_has_alternative_bit_fast_example_5():
    """Test has_alternative_bit_fast with input 5, expected True."""
    assert has_alternative_bit_fast(5) is True

def test_has_alternative_bit_fast_example_7():
    """Test has_alternative_bit_fast with input 7, expected False."""
    assert has_alternative_bit_fast(7) is False

def test_has_alternative_bit_fast_example_10():
    """Test has_alternative_bit_fast with input 10, expected True."""
    assert has_alternative_bit_fast(10) is True

def test_has_alternative_bit_fast_edge_case_0():
    """Test has_alternative_bit_fast with input 0, expected True."""
    assert has_alternative_bit_fast(0) is True

def test_has_alternative_bit_fast_edge_case_1():
    """Test has_alternative_bit_fast with input 1, expected True."""
    assert has_alternative_bit_fast(1) is True