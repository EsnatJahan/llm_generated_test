import pytest
from source_module import bitwise_addition_recursive

def test_bitwise_addition_known_cases():
    """Tests bitwise_addition_recursive with known correct values from documentation."""
    # bitwise_addition_recursive(4, 5) -> 9
    assert bitwise_addition_recursive(4, 5) == 9
    # bitwise_addition_recursive(8, 9) -> 17
    assert bitwise_addition_recursive(8, 9) == 17
    # bitwise_addition_recursive(0, 4) -> 4
    assert bitwise_addition_recursive(0, 4) == 4

def test_bitwise_addition_zero_inputs():
    """Tests addition when one input is zero."""
    # bitwise_addition_recursive(0, 4) is covered above, testing (4, 0)
    assert bitwise_addition_recursive(4, 0) == 4
    assert bitwise_addition_recursive(0, 0) == 0

def test_bitwise_addition_simple_addition_no_carry():
    """Tests addition where there is no carry (XOR is the sum)."""
    # 1 + 2 = 3 (01 + 10 = 11, XOR=3, Carry=0)
    assert bitwise_addition_recursive(1, 2) == 3
    # 5 + 2 = 7 (101 + 010 = 111, XOR=7, Carry=0)
    assert bitwise_addition_recursive(5, 2) == 7

def test_bitwise_addition_with_carry():
    """Tests addition where a carry occurs, requiring recursion."""
    # 4 + 5 = 9 (100 + 101 = 1001. XOR=5, Carry=4. Recurse on (5, 4<<1=8))
    assert bitwise_addition_recursive(4, 5) == 9
    # 8 + 9 = 17 (1000 + 1001 = 10001. XOR=1, Carry=8. Recurse on (1, 8<<1=16))
    assert bitwise_addition_recursive(8, 9) == 17

def test_bitwise_addition_larger_numbers_with_carry():
    """Tests addition with larger numbers that generate multiple carries."""
    # 10 + 10 = 20
    assert bitwise_addition_recursive(10, 10) == 20
    # 15 + 15 = 30
    assert bitwise_addition_recursive(15, 15) == 30
    # 13 + 14 = 27
    assert bitwise_addition_recursive(13, 14) == 27

def test_bitwise_addition_negative_input_raises_value_error():
    """Tests that a ValueError is raised if either input is negative."""
    with pytest.raises(ValueError, match="Both arguments MUST be non-negative!"):
        bitwise_addition_recursive(-1, 9)
    with pytest.raises(ValueError, match="Both arguments MUST be non-negative!"):
        bitwise_addition_recursive(1, -9)
    with pytest.raises(ValueError, match="Both arguments MUST be non-negative!"):
        bitwise_addition_recursive(-5, -5)

def test_bitwise_addition_non_integer_input_raises_type_error():
    """Tests that a TypeError is raised if inputs are not integers."""
    with pytest.raises(TypeError, match="Both arguments MUST be integers!"):
        bitwise_addition_recursive(4.5, 9)
    with pytest.raises(TypeError, match="Both arguments MUST be integers!"):
        bitwise_addition_recursive('4', 9)
    with pytest.raises(TypeError, match="Both arguments MUST be integers!"):
        bitwise_addition_recursive('4.5', 9)