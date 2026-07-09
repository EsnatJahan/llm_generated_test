import pytest
from source_module import proper_fractions
from math import gcd

def test_proper_fractions_standard_case_ten():
    """Tests proper_fractions with a standard denominator of 10."""
    expected = ['1/10', '3/10', '7/10', '9/10']
    assert proper_fractions(10) == expected

def test_proper_fractions_standard_case_five():
    """Tests proper_fractions with a standard denominator of 5."""
    expected = ['1/5', '2/5', '3/5', '4/5']
    assert proper_fractions(5) == expected

def test_proper_fractions_denominator_one():
    """Tests proper_fractions when the denominator is 1 (should return empty list)."""
    # range(1, 1) is empty, so the result should be []
    assert proper_fractions(1) == []

def test_proper_fractions_denominator_two():
    """Tests proper_fractions with a small even denominator (2)."""
    # Numerator range is (1, 2), so only numerator=1. gcd(1, 2) = 1.
    expected = ['1/2']
    assert proper_fractions(2) == expected

def test_proper_fractions_denominator_prime():
    """Tests proper_fractions with a prime denominator (7)."""
    # Numerators: 1, 2, 3, 4, 5, 6. All are coprime to 7.
    expected = ['1/7', '2/7', '3/7', '4/7', '5/7', '6/7']
    assert proper_fractions(7) == expected

def test_proper_fractions_denominator_with_gcd_one():
    """Tests proper_fractions where some numerators are coprime (e.g., 12)."""
    # Denominator 12. Numerators: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11.
    # Coprime to 12: 1, 5, 7, 11
    expected = ['1/12', '5/12', '7/12', '11/12']
    assert proper_fractions(12) == expected

def test_proper_fractions_edge_case_zero_denominator():
    """Tests proper_fractions with a denominator of 0, expecting an empty list."""
    assert proper_fractions(0) == []

def test_proper_fractions_error_negative_denominator():
    """Tests that a ValueError is raised for a negative denominator."""
    with pytest.raises(ValueError, match="The Denominator Cannot be less than 0"):
        proper_fractions(-15)

def test_proper_fractions_error_float_denominator():
    """Tests that a ValueError is raised for a float denominator."""
    with pytest.raises(ValueError, match="The Denominator must be an integer"):
        proper_fractions(1.2)

def test_proper_fractions_type_check_integer():
    """Tests that proper_fractions correctly handles positive integer inputs."""
    # This is a general check, covered by previous tests, but ensures positive integers work.
    assert isinstance(proper_fractions(3), list)

def test_proper_fractions_type_check_zero():
    """Tests that proper_fractions correctly handles zero input."""
    assert proper_fractions(0) == []