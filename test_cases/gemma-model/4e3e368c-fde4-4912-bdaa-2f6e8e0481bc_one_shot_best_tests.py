import pytest
from source_module import power_of_4

def test_power_of_4_known_true_cases():
    """Tests known inputs that should return True (powers of 4)."""
    assert power_of_4(1) is True
    assert power_of_4(4) is True
    assert power_of_4(64) is True

def test_power_of_4_known_false_cases():
    """Tests known inputs that should return False."""
    assert power_of_4(2) is False
    assert power_of_4(6) is False
    assert power_of_4(8) is False
    assert power_of_4(17) is False

def test_power_of_4_zero_input_raises_value_error():
    """Tests that passing 0 raises a ValueError as per doctest."""
    with pytest.raises(ValueError, match="number must be positive"):
        power_of_4(0)

def test_power_of_4_negative_input_raises_value_error():
    """Tests that passing a negative number raises a ValueError as per doctest."""
    with pytest.raises(ValueError, match="number must be positive"):
        power_of_4(-1)

def test_power_of_4_float_input_raises_type_error():
    """Tests that passing a float raises a TypeError as per doctest."""
    with pytest.raises(TypeError, match="number must be an integer"):
        power_of_4(1.2)

def test_power_of_4_non_power_of_2_raises_false():
    """Tests a number that is not a power of 2 (should return False)."""
    assert power_of_4(3) is False
    assert power_of_4(5) is False
    assert power_of_4(7) is False

def test_power_of_4_large_power_of_4():
    """Tests a larger power of 4 (e.g., 4^5 = 1024)."""
    # 1024 is 2^10, and 10 is odd, so it should be True
    assert power_of_4(1024) is True