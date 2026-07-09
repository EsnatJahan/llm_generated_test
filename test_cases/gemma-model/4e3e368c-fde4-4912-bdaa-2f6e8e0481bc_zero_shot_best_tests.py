import pytest
from source_module import power_of_4

def test_power_of_4_zero_raises_value_error():
    """Test that power_of_4 raises ValueError for input 0."""
    with pytest.raises(ValueError, match="number must be positive"):
        power_of_4(0)

def test_power_of_4_negative_raises_value_error():
    """Test that power_of_4 raises ValueError for negative numbers."""
    with pytest.raises(ValueError, match="number must be positive"):
        power_of_4(-1)

def test_power_of_4_float_raises_type_error():
    """Test that power_of_4 raises TypeError for float input."""
    with pytest.raises(TypeError, match="number must be an integer"):
        power_of_4(1.2)

def test_power_of_4_one_is_true():
    """Test the base case: 1 is a power of 4 (4^0)."""
    assert power_of_4(1) is True

def test_power_of_4_powers_of_4_are_true():
    """Test known powers of 4."""
    assert power_of_4(4) is True
    assert power_of_4(64) is True
    # 4^1 = 4, 4^2 = 16, 4^3 = 64, 4^4 = 256
    assert power_of_4(16) is True
    assert power_of_4(256) is True

def test_power_of_4_powers_of_2_but_not_powers_of_4_are_false():
    """Test powers of 2 that are not powers of 4 (e.g., 2, 8)."""
    assert power_of_4(2) is False
    assert power_of_4(8) is False
    assert power_of_4(32) is False

def test_power_of_4_non_powers_of_2_are_false():
    """Test numbers that are not powers of 2 (e.g., 6, 17)."""
    assert power_of_4(6) is False
    assert power_of_4(17) is False
    assert power_of_4(3) is False

def test_power_of_4_other_non_powers_of_4_are_false():
    """Test other numbers that are powers of 2 but not powers of 4."""
    # 2^1 = 2 (False)
    # 2^3 = 8 (False)
    # 2^5 = 32 (False)
    assert power_of_4(32) is False
    assert power_of_4(128) is False

def test_power_of_4_large_power_of_4():
    """Test a larger power of 4."""
    # 4^5 = 1024
    assert power_of_4(1024) is True