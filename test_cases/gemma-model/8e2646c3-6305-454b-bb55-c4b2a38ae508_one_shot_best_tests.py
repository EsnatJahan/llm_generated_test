import pytest
from source_module import bell_numbers, _binomial_coefficient

def test_bell_numbers_negative_input_raises_value_error():
    """Test that bell_numbers raises a ValueError for negative max_set_length."""
    with pytest.raises(ValueError, match="max_set_length must be non-negative"):
        bell_numbers(-2)

def test_bell_numbers_zero_length():
    """Test bell_numbers for max_set_length = 0, expecting [1]."""
    expected = [1]
    assert bell_numbers(0) == expected

def test_bell_numbers_length_one():
    """Test bell_numbers for max_set_length = 1, expecting [1, 1]."""
    expected = [1, 1]
    assert bell_numbers(1) == expected

def test_bell_numbers_length_five():
    """Test bell_numbers for max_set_length = 5, expecting [1, 1, 2, 5, 15, 52]."""
    expected = [1, 1, 2, 5, 15, 52]
    assert bell_numbers(5) == expected

def test_bell_numbers_length_large():
    """Test bell_numbers for a slightly larger length (e.g., 3)."""
    # Bell(0)=1, Bell(1)=1, Bell(2)=2, Bell(3)=5
    expected = [1, 1, 2, 5]
    assert bell_numbers(3) == expected

def test_binomial_coefficient_known_values():
    """Test _binomial_coefficient against known values from documentation."""
    # C(5, 2) = 10
    assert _binomial_coefficient(5, 2) == 10
    # C(6, 3) = 20
    assert _binomial_coefficient(6, 3) == 20

def test_binomial_coefficient_edge_case_zero_choose():
    """Test _binomial_coefficient when elements_to_choose is 0."""
    # C(n, 0) should be 1
    assert _binomial_coefficient(10, 0) == 1

def test_binomial_coefficient_edge_case_all_choose():
    """Test _binomial_coefficient when elements_to_choose equals total_elements."""
    # C(n, n) should be 1
    assert _binomial_coefficient(10, 10) == 1

def test_binomial_coefficient_symmetry():
    """Test binomial coefficient symmetry C(n, k) = C(n, n-k)."""
    # C(10, 3) = 120. C(10, 7) should also be 120.
    assert _binomial_coefficient(10, 3) == _binomial_coefficient(10, 7)
    assert _binomial_coefficient(10, 3) == 120