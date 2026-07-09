import pytest
from source_module import is_pronic

def test_is_pronic_known_true_values():
    """Tests is_pronic with known Pronic numbers that should return True."""
    assert is_pronic(0) is True
    assert is_pronic(2) is True
    assert is_pronic(6) is True
    assert is_pronic(30) is True
    assert is_pronic(2147441940) is True
    assert is_pronic(9223372033963249500) is True

def test_is_pronic_known_false_values():
    """Tests is_pronic with known numbers that should return False."""
    assert is_pronic(-1) is False
    assert is_pronic(5) is False
    assert is_pronic(8) is False
    assert is_pronic(32) is False

def test_is_pronic_non_pronic_numbers():
    """Tests is_pronic with various non-pronic integers."""
    # Test small non-pronic numbers
    assert is_pronic(1) is False  # 1 = m(m+1) -> m^2 + m - 1 = 0, no integer solution
    assert is_pronic(3) is False
    assert is_pronic(4) is False
    assert is_pronic(5) is False
    assert is_pronic(7) is False
    assert is_pronic(8) is False
    assert is_pronic(10) is False

def test_is_pronic_negative_numbers():
    """Tests is_pronic with negative integers, which should always be False."""
    assert is_pronic(-2) is False
    assert is_pronic(-10) is False

def test_is_pronic_odd_numbers():
    """Tests is_pronic with positive odd numbers, which should always be False."""
    # The implementation checks `number % 2 == 1` and returns False.
    assert is_pronic(1) is False
    assert is_pronic(3) is False
    assert is_pronic(9) is False
    assert is_pronic(15) is False

def test_is_pronic_float_input_raises_type_error():
    """Tests that passing a float raises a TypeError as per doctest."""
    with pytest.raises(TypeError) as excinfo:
        is_pronic(6.0)
    assert "Input value of [number=6.0] must be an integer" in str(excinfo.value)

def test_is_pronic_non_integer_input_raises_type_error():
    """Tests that passing a non-integer type (like a string) raises a TypeError."""
    with pytest.raises(TypeError) as excinfo:
        is_pronic("6")
    assert "Input value of [number=6]" in str(excinfo.value)