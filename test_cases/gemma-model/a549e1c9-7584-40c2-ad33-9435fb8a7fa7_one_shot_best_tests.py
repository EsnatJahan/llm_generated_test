import pytest
from source_module import catalan_numbers

def test_catalan_numbers_known_case_5():
    """Test catalan_numbers with upper_limit = 5, checking against known values."""
    expected = [1, 1, 2, 5, 14, 42]
    assert catalan_numbers(5) == expected

def test_catalan_numbers_known_case_2():
    """Test catalan_numbers with upper_limit = 2, checking against known values."""
    expected = [1, 1, 2]
    assert catalan_numbers(2) == expected

def test_catalan_numbers_edge_case_zero_limit():
    """Test the boundary condition where upper_limit is 0."""
    # C(0) = 1. The list should contain only C(0).
    expected = [1]
    assert catalan_numbers(0) == expected

def test_catalan_numbers_edge_case_negative_limit_raises_value_error():
    """Test that a negative upper_limit raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        catalan_numbers(-1)
    assert "Limit for the Catalan sequence must be ≥ 0" in str(excinfo.value)

def test_catalan_numbers_small_positive_limit_1():
    """Test the smallest positive limit, upper_limit = 1."""
    # C(0)=1, C(1)=1. List should be [1, 1]
    expected = [1, 1]
    assert catalan_numbers(1) == expected

def test_catalan_numbers_medium_limit_3():
    """Test catalan_numbers with upper_limit = 3."""
    # C(0)=1, C(1)=1, C(2)=2, C(3) = C(0)C(2) + C(1)C(1) + C(2)C(0) = 1*2 + 1*1 + 2*1 = 5
    # Expected: [C(0), C(1), C(2), C(3)] = [1, 1, 2, 5]
    expected = [1, 1, 2, 5]
    assert catalan_numbers(3) == expected

def test_catalan_numbers_medium_limit_4():
    """Test catalan_numbers with upper_limit = 4."""
    # C(4) = C(0)C(3) + C(1)C(2) + C(2)C(1) + C(3)C(0) = 1*5 + 1*2 + 2*1 + 5*1 = 14
    # Expected: [1, 1, 2, 5, 14]
    expected = [1, 1, 2, 5, 14]
    assert catalan_numbers(4) == expected