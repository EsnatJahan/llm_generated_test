import pytest
from collections import Counter
from source_module import get_factors, get_greatest_common_divisor

def test_get_factors_known_cases():
    """Tests get_factors with known values from documentation."""
    # Test case for 45
    expected_45 = Counter({3: 2, 5: 1})
    assert get_factors(45) == expected_45

    # Test case for 2520
    expected_2520 = Counter({2: 3, 3: 2, 5: 1, 7: 1})
    assert get_factors(2520) == expected_2520

    # Test case for prime number 23
    expected_23 = Counter({23: 1})
    assert get_factors(23) == expected_23

def test_get_factors_edge_cases():
    """Tests get_factors with edge cases like 1 and non-positive numbers."""
    # Test case for 1
    expected_1 = Counter({1: 1})
    assert get_factors(1) == expected_1

    # Test case for 0 (should raise TypeError based on doctest)
    with pytest.raises(TypeError, match="number must be integer and greater than zero"):
        get_factors(0)

    # Test case for negative number (should raise TypeError based on doctest)
    with pytest.raises(TypeError, match="number must be integer and greater than zero"):
        get_factors(-1)

    # Test case for float (should raise TypeError based on doctest)
    with pytest.raises(TypeError, match="number must be integer and greater than zero"):
        get_factors(1.5)

def test_get_factors_with_custom_factor():
    """Tests get_factors when a specific starting factor is provided."""
    # Test with factor=2 for number 12
    # Factors of 12: 2, 6, 3, 4, 12.
    # If factor starts at 2:
    # 12 % 2 == 0 -> factors[2]+=1, recurse on 6
    # 6 % 2 == 0 -> factors[2]+=1, recurse on 3
    # 3 % 2 != 0 -> recurse on get_factors(3, factors, 3)
    # 3 == 3 -> factors[3]+=1, return
    # Final factors should include {2: 2, 3: 1} if we trace carefully, but the function logic is complex.
    # Let's rely on the recursive definition and check a simpler case.

    # Test with factor=3 for number 9
    # 9 % 3 == 0 -> factors[3]+=1, recurse on 3
    # 3 == 3 -> factors[3]+=1, return
    # Expected: {3: 2}
    expected_9_with_factor_3 = Counter({3: 2})
    assert get_factors(9, factor=3) == expected_9_with_factor_3

    # Test with factor=2 for number 12 (Expected factors: {2: 2, 3: 1})
    # Tracing get_factors(12, factor=2):
    # 1. 12 % 2 == 0. factors[2]=1. Recurse get_factors(6, factors, 2)
    # 2. 6 % 2 == 0. factors[2]=2. Recurse get_factors(3, factors, 2)
    # 3. 3 % 2 != 0. Recurse get_factors(3, factors, 3)
    # 4. 3 == 3. factors[3]=1. Return factors updated.
    expected_12_with_factor_2 = Counter({2: 2, 3: 1})
    assert get_factors(12, factor=2) == expected_12_with_factor_2


def test_get_greatest_common_divisor_known_cases():
    """Tests get_greatest_common_divisor with known results."""
    # Test case 1: gcd(18, 45) = 9
    assert get_greatest_common_divisor(18, 45) == 9

    # Test case 2: gcd(

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from collections import Counter
from source_module import get_factors, get_greatest_common_divisor

def test_get_factors_base_case_one():
    """
    FIX: Test the base case for get_factors(1) which is explicitly handled in the match statement.
    Expected: Counter({1: 1}) based on doctest inference.
    """
    result = get_factors(1)
    assert result == Counter({1: 1})

def test_get_factors_zero_raises_type_error():
    """
    FIX: Test the behavior when input is 0, which should raise a TypeError according to doctests.
    """
    with pytest.raises(TypeError, match="number must be integer and greater than zero"):
        get_factors(0)

def test_get_factors_negative_raises_type_error():
    """
    FIX: Test the behavior when input is negative, which should raise a TypeError according to doctests.
    """
    with pytest.raises(TypeError, match="number must be integer and greater than zero"):
        get_factors(-1)

def test_get_factors_float_raises_type_error():
    """
    FIX: Test the behavior when input is a float, which should raise a TypeError according to doctests.
    """
    with pytest.raises(TypeError, match="number must be integer and greater than zero"):
        get_factors(1.5)

def test_get_factors_standard_case_45():
    """
    Test a known case to ensure the recursive logic works correctly for a standard number.
    Expected: Counter({3: 2, 5: 1}) based on doctest.
    """
    expected = Counter({3: 2, 5: 1})
    result = get_factors(45)
    assert result == expected

def test_get_factors_standard_case_2520():
    """
    Test another known case to ensure the recursive logic works correctly for a larger number.
    Expected: Counter({2: 3, 3: 2, 5: 1, 7: 1}) based on doctest.
    """
    expected = Counter({2: 3, 3: 2, 5: 1, 7: 1})
    result = get_factors(2520)
    assert result == expected

def test_get_factors_prime_number_23():
    """
    Test a prime number case.
    Expected: Counter({23: 1}) based on doctest.
    """
    expected = Counter({23: 1})
    result = get_factors(23)
    assert result == expected

def test_get_factors_edge_case_one():
    """
    Test the edge case where the number is 1, ensuring it returns {1: 1}.
    This covers the specific branch `case int(number) if number == 1:`.
    """
    result = get_factors(1)
    assert result == Counter({1: 1})

def test_get_greatest_common_divisor_known_cases():
    """
    Test all known GCD cases provided in the documentation to ensure correctness.
    """
    # Test 1: gcd(18, 45) -> 9
    assert get_greatest_common_divisor(18, 45) == 9
    # Test 2: gcd(23, 37) -> 1
    assert get_greatest_common_divisor(23, 37) == 1
    # Test 3: gcd(2520, 8350) -> 10
    assert get_greatest_common_divisor(2520, 8350) == 10
    # Test 4: gcd(1, 2, 3, 4, 5, 6, 7, 8, 9, 10) -> 1
    assert get_greatest_common_divisor(1, 2, 3, 4, 5, 6, 7, 8, 9, 10) == 1

def test_get_greatest_common_divisor_negative_input_raises_exception():
    """
    Test that passing negative numbers raises an Exception as documented.
    """