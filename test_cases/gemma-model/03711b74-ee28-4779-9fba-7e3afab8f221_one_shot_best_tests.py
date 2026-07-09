import pytest
from source_module import binary_and

def test_binary_and_known_cases():
    """Test binary_and with known correct values from documentation."""
    assert binary_and(25, 32) == '0b000000'
    assert binary_and(37, 50) == '0b100000'
    assert binary_and(21, 30) == '0b10100'
    assert binary_and(58, 73) == '0b0001000'
    assert binary_and(0, 255) == '0b00000000'
    assert binary_and(256, 256) == '0b100000000'

def test_binary_and_zero_input():
    """Test binary_and when one input is zero."""
    # Based on doctest: binary_and(0, 255) -> '0b00000000'
    assert binary_and(0, 255) == '0b00000000'
    # Test symmetry (order doesn't matter for the bitwise AND logic)
    assert binary_and(255, 0) == '0b00000000'

def test_binary_and_positive_integers():
    """Test binary_and with standard positive integers."""
    # 25 (11001) & 32 (100000) -> 0
    assert binary_and(25, 32) == '0b000000'
    # 37 (100101) & 50 (110010) -> 100000 (32)
    assert binary_and(37, 50) == '0b100000'
    # 21 (10101) & 30 (11110) -> 10100 (20)
    assert binary_and(21, 30) == '0b10100'

def test_binary_and_large_numbers():
    """Test binary_and with larger positive integers."""
    # 256 (100000000) & 256 (100000000) -> 100000000
    assert binary_and(256, 256) == '0b100000000'
    # Test case where result is 0
    # 1 (1) & 2 (10) -> 0
    assert binary_and(1, 2) == '0b000000'

def test_binary_and_negative_input_raises_value_error():
    """Test that binary_and raises ValueError for negative inputs."""
    with pytest.raises(ValueError) as excinfo:
        binary_and(-1, 5)
    assert "the value of both inputs must be positive" in str(excinfo.value)

    with pytest.raises(ValueError) as excinfo:
        binary_and(10, -2)
    assert "the value of both inputs must be positive" in str(excinfo.value)

    with pytest.raises(ValueError):
        binary_and(-1, -1)

def test_binary_and_non_integer_input_raises_type_error():
    """
    Test that binary_and raises TypeError when non-integer types are passed,
    as implied by the doctests (e.g., float or str).
    """
    # Test float input (as per doctest: binary_and(0, 1.1))
    with pytest.raises(ValueError) as excinfo:
        # The implementation uses format(a, "b"), which fails for floats
        binary_and(0, 1.1)
    # Note: The doctest expects ValueError for float, not TypeError as written in the prompt's doctest description.
    # We test based on the actual code behavior (which raises ValueError due to format() failing on float).
    assert "the value of both inputs must be positive" in str(excinfo.value)

    # Test string input (as per