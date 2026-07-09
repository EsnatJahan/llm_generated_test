import pytest
from source_module import proper_fractions
from math import gcd

def test_proper_fractions_standard_case_ten():
    """Tests proper_fractions with a denominator of 10, checking against the doctest."""
    expected = ['1/10', '3/10', '7/10', '9/10']
    assert proper_fractions(10) == expected

def test_proper_fractions_standard_case_five():
    """Tests proper_fractions with a denominator of 5, checking against the doctest."""
    expected = ['1/5', '2/5', '3/5', '4/5']
    assert proper_fractions(5) == expected

def test_proper_fractions_edge_case_zero_denominator():
    """Tests proper_fractions with a denominator of 0, expecting an empty list."""
    assert proper_fractions(0) == []

def test_proper_fractions_edge_case_one_denominator():
    """Tests proper_fractions with a denominator of 1, expecting an empty list since range(1, 1) is empty."""
    assert proper_fractions(1) == []

def test_proper_fractions_case_with_gcd_one():
    """Tests a denominator where all numerators from 1 to denominator-1 are coprime (e.g., prime denominator)."""
    # Denominator 7: numerators 1, 2, 3, 4, 5, 6. gcd(n, 7) == 1 for all.
    expected = ['1/7', '2/7', '3/7', '4/7', '5/7', '6/7']
    assert proper_fractions(7) == expected

def test_proper_fractions_case_with_gcd_not_one():
    """Tests a denominator where some numerators share a common factor with the denominator (e.g., 10)."""
    # Denominator 10: numerators 1, 2, 3, 4, 5, 6, 7, 8, 9.
    # gcd(2, 10)=2, gcd(4, 10)=2, gcd(5, 10)=5, gcd(6, 10)=2, gcd(8, 10)=2
    # Expected coprime numerators: 1, 3, 7, 9
    expected = ['1/10', '3/10', '7/10', '9/10']
    assert proper_fractions(10) == expected

def test_proper_fractions_negative_denominator_raises_value_error():
    """Tests that a negative denominator raises a ValueError as per documentation."""
    with pytest.raises(ValueError, match="The Denominator Cannot be less than 0"):
        proper_fractions(-15)

def test_proper_fractions_float_denominator_raises_value_error():
    """Tests that a float denominator raises a ValueError as per documentation."""
    with pytest.raises(ValueError, match="The Denominator must be an integer"):
        proper_fractions(1.2)

def test_proper_fractions_large_denominator():
    """Tests a larger denominator to ensure the logic holds."""
    # Denominator 12. Coprime numerators: 1, 5, 7, 11
    # (2, 3, 4, 6, 8, 9, 10 are not coprime)
    expected = ['1/12', '5/12', '7/12', '11/12']
    assert proper_fractions(12) == expected