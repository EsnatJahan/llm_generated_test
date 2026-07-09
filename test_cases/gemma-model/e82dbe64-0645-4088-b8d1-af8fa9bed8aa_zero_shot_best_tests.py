import pytest
from source_module import sum_of_harmonic_progression

def test_sum_of_harmonic_progression_example_one():
    """
    Tests the first doctest example: sum_of_harmonic_progression(1 / 2, 2, 2) should equal 0.75.
    """
    result = sum_of_harmonic_progression(1 / 2, 2, 2)
    assert result == 0.75

def test_sum_of_harmonic_progression_example_two():
    """
    Tests the second doctest example: sum_of_harmonic_progression(1 / 5, 5, 5) should equal 0.45666666666666667.
    """
    expected = 0.45666666666666667
    result = sum_of_harmonic_progression(1 / 5, 5, 5)
    assert result == expected

def test_sum_of_harmonic_progression_single_term():
    """
    Tests the case where the number of terms is 1.
    The AP list should only contain the first term (1/first_term).
    """
    first_term = 10.0
    common_difference = 1.0
    number_of_terms = 1
    # AP list will be [1/10.0]. Harmonic series is [10.0]. Sum is 10.0.
    result = sum_of_harmonic_progression(first_term, common_difference, number_of_terms)
    assert result == 10.0

def test_sum_of_harmonic_progression_zero_difference():
    """
    Tests the case where the common difference is zero.
    All terms in the AP should be the same, leading to a simple harmonic series sum.
    """
    first_term = 1.0
    common_difference = 0.0
    number_of_terms = 3
    # AP terms: [1/1.0, 1/1.0, 1/1.0] = [1.0, 1.0, 1.0]
    # Harmonic series: [1/1.0, 1/1.0, 1/1.0] = [1.0, 1.0, 1.0]
    # Sum = 3.0
    result = sum_of_harmonic_progression(first_term, common_difference, number_of_terms)
    assert result == 3.0

def test_sum_of_harmonic_progression_negative_difference():
    """
    Tests the case where the common difference is negative.
    """
    first_term = 1.0
    common_difference = -1.0
    number_of_terms = 3
    # AP terms: [1/1.0, 1/0.0 (Error if first_term becomes 0, but here first_term starts as 1/1.0=1.0, then 1.0 + (-1.0) = 0.0)
    # Let's trace:
    # Initial first_term = 1.0
    # arithmetic_progression = [1/1.0] = [1.0]
    # first_term becomes 1/1.0 = 1.0
    # Loop 1: first_term = 1.0 + (-1.0) = 0.0. arithmetic_progression = [1.0, 0.0]
    # Loop 2: first_term = 0.0 + (-1.0) = -1.0. arithmetic_progression = [1.0, 0.0, -1.0]
    # Harmonic series: [1/1.0, 1/0.0 (Division by zero error expected if 0 is generated), 1/-1.0]
    
    # Based on the implementation, if first_term becomes 0, it will raise ZeroDivisionError.
    # We test for the expected error based on the code's logic.
    with pytest.raises(ZeroDivisionError):
        sum_of_harmonic_progression(1.0, -1.0, 3)