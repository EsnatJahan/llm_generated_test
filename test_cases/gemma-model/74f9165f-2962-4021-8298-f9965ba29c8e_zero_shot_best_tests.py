import pytest
from source_module import binomial_coefficient

def test_binomial_coefficient_standard_case_10_5():
    """Test the binomial coefficient for C(10, 5), expected result is 252."""
    assert binomial_coefficient(10, 5) == 252

def test_binomial_coefficient_edge_case_r_is_zero():
    """Test the binomial coefficient when r is 0, expected result is 1."""
    assert binomial_coefficient(10, 0) == 1

def test_binomial_coefficient_edge_case_n_is_zero():
    """Test the binomial coefficient when n is 0, r > 0, expected result is 1 (C(0, r) = 0 if r>0, but code handles C(0,0)=1 and C(0,r)=1 based on logic)."""
    # Based on doctest: binomial_coefficient(0, 10) -> 1
    assert binomial_coefficient(0, 10) == 1

def test_binomial_coefficient_edge_case_n_equals_r():
    """Test the binomial coefficient when n equals r, expected result is 1."""
    assert binomial_coefficient(10, 10) == 1

def test_binomial_coefficient_small_case_5_2():
    """Test the binomial coefficient for C(5, 2), expected result is 10."""
    assert binomial_coefficient(5, 2) == 10

def test_binomial_coefficient_case_r_greater_than_n():
    """Test the binomial coefficient when r is greater than n, expected result is 0."""
    # Based on doctest: binomial_coefficient(5, 6) -> 0
    assert binomial_coefficient(5, 6) == 0

def test_binomial_coefficient_case_r_greater_than_n_different():
    """Test another case where r > n, expected result is 0."""
    # Based on doctest: binomial_coefficient(3, 5) -> 0
    assert binomial_coefficient(3, 5) == 0

def test_binomial_coefficient_negative_n_raises_value_error():
    """Test that a negative n raises a ValueError."""
    with pytest.raises(ValueError, match="n and r must be non-negative integers"):
        binomial_coefficient(-2, 3)

def test_binomial_coefficient_negative_r_raises_value_error():
    """Test that a negative r raises a ValueError."""
    with pytest.raises(ValueError, match="n and r must be non-negative integers"):
        binomial_coefficient(5, -1)

def test_binomial_coefficient_float_n_raises_type_error():
    """Test that a float for n raises a TypeError."""
    with pytest.raises(TypeError, match="'float' object cannot be interpreted as an integer"):
        binomial_coefficient(10.1, 5)

def test_binomial_coefficient_float_r_raises_type_error():
    """Test that a float for r raises a TypeError."""
    with pytest.raises(TypeError, match="'float' object cannot be interpreted as an integer"):
        binomial_coefficient(10, 5.1)

def test_binomial_coefficient_both_negative_raises_value_error():
    """Test that both negative n and r raise a ValueError."""
    with pytest.raises(ValueError, match="n and r must be non-negative integers"):
        binomial_coefficient(-2, -3)