import pytest
from source_module import catalan_numbers

def test_catalan_numbers_standard_case_n_5():
    """Test catalan_numbers with a standard input n=5, checking against known values."""
    expected = [1, 1, 2, 5, 14, 42]
    result = catalan_numbers(5)
    assert result == expected

def test_catalan_numbers_small_case_n_2():
    """Test catalan_numbers with a small input n=2, checking against known values."""
    expected = [1, 1, 2]
    result = catalan_numbers(2)
    assert result == expected

def test_catalan_numbers_base_case_n_0():
    """Test catalan_numbers for the base case n=0."""
    # C(0) = 1. The list should contain C(0).
    expected = [1]
    result = catalan_numbers(0)
    assert result == expected

def test_catalan_numbers_edge_case_negative_input():
    """Test that a negative input raises a ValueError as specified in the docstring."""
    with pytest.raises(ValueError) as excinfo:
        catalan_numbers(-1)
    assert "Limit for the Catalan sequence must be ≥ 0" in str(excinfo.value)

def test_catalan_numbers_edge_case_negative_input_large():
    """Test that a large negative input raises a ValueError."""
    with pytest.raises(ValueError):
        catalan_numbers(-10)

def test_catalan_numbers_boundary_case_n_1():
    """Test catalan_numbers for n=1, checking the sequence [C(0), C(1)]."""
    # C(0) = 1, C(1) = 1
    expected = [1, 1]
    result = catalan_numbers(1)
    assert result == expected

def test_catalan_numbers_boundary_case_n_3():
    """Test catalan_numbers for n=3, checking the sequence [C(0), C(1), C(2), C(3)]."""
    # C(0)=1, C(1)=1, C(2)=2, C(3) = C(0)C(2) + C(1)C(1) + C(2)C(0) = 1*2 + 1*1 + 2*1 = 5
    expected = [1, 1, 2, 5]
    result = catalan_numbers(3)
    assert result == expected

def test_catalan_numbers_large_input_n_4():
    """Test catalan_numbers for n=4."""
    # C(4) = C(0)C(3) + C(1)C(2) + C(2)C(1) + C(3)C(0) = 1*5 + 1*2 + 2*1 + 5*1 = 14
    expected = [1, 1, 2, 5, 14]
    result = catalan_numbers(4)
    assert result == expected