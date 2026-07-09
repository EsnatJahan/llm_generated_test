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

def test_bell_numbers_length_two():
    """Test bell_numbers for max_set_length = 2.
    Bell(0)=1, Bell(1)=1, Bell(2) = C(1,0)*Bell(0) + C(1,1)*Bell(1) = 1*1 + 1*1 = 2.
    Expected: [1, 1, 2].
    """
    expected = [1, 1, 2]
    assert bell_numbers(2) == expected

def test_bell_numbers_length_three():
    """Test bell_numbers for max_set_length = 3.
    Bell(0)=1, Bell(1)=1, Bell(2)=2.
    Bell(3) = C(2,0)*Bell(0) + C(2,1)*Bell(1) + C(2,2)*Bell(2)
           = 1*1 + 2*1 + 1*2 = 1 + 2 + 2 = 5.
    Expected: [1, 1, 2, 5].
    """
    expected = [1, 1, 2, 5]
    assert bell_numbers(3) == expected

def test_binomial_coefficient_standard_case_10():
    """Test _binomial_coefficient for C(5, 2), expecting 10."""
    assert _binomial_coefficient(5, 2) == 10

def test_binomial_coefficient_standard_case_20():
    """Test _binomial_coefficient for C(6, 3), expecting 20."""
    assert _binomial_coefficient(6, 3) == 20

def test_binomial_coefficient_edge_case_choose_zero():
    """Test _binomial_coefficient when elements_to_choose is 0, expecting 1."""
    assert _binomial_coefficient(10, 0) == 1

def test_binomial_coefficient_edge_case_choose_total():
    """Test _binomial_coefficient when elements_to_choose equals total_elements, expecting 1."""
    assert _binomial_coefficient(10, 10) == 1

def test_binomial_coefficient_edge_case_choose_one():
    """Test _binomial_coefficient for C(5, 1), expecting 5."""
    assert _binomial_coefficient(5, 1) == 5

def test_binomial_coefficient_symmetry_property():
    """Test binomial coefficient symmetry C(n, k) = C(n, n-k). C(5, 3) should equal C(5, 2) = 10."""
    assert _binomial_coefficient(5, 3) == 10
    assert _binomial_coefficient(5, 2) == 10