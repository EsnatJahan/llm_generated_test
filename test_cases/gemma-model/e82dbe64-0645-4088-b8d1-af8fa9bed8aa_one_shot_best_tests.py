import pytest
from source_module import sum_of_harmonic_progression

def test_sum_of_harmonic_progression_doc_test_one():
    """Tests the first doctest example: sum_of_harmonic_progression(1 / 2, 2, 2) should be 0.75."""
    expected_value = 0.75
    result = sum_of_harmonic_progression(1 / 2, 2, 2)
    assert result == expected_value

def test_sum_of_harmonic_progression_doc_test_two():
    """Tests the second doctest example: sum_of_harmonic_progression(1 / 5, 5, 5) should match the expected float."""
    expected_value = 0.45666666666666667
    result = sum_of_harmonic_progression(1 / 5, 5, 5)
    # Use pytest.approx for floating point comparisons
    assert result == pytest.approx(expected_value)

def test_sum_of_harmonic_progression_integer_terms():
    """Tests a case with an integer number of terms."""
    # Test case: first_term=1/3, common_difference=1/3, number_of_terms=3
    # AP terms: 1/(1/3)=3, 3 + 1/3 = 10/3, 10/3 + 1/3 = 11/3
    # HP terms: 1/3, 3/10, 3/11
    # Sum: 1/3 + 3/10 + 3/11 = 0.333... + 0.3 + 0.2727... approx 0.906
    first_term = 1 / 3
    common_difference = 1 / 3
    number_of_terms = 3
    
    # Calculation check:
    # AP starts with 1/first_term = 3
    # AP sequence: [3, 3 + 1/3, 3 + 2/3] = [3, 10/3, 11/3]
    # HP sequence: [1/3, 3/10, 3/11]
    expected_sum = 1/3 + (3/10) + (3/11)
    result = sum_of_harmonic_progression(first_term, common_difference, number_of_terms)
    assert result == pytest.approx(expected_sum)

def test_sum_of_harmonic_progression_single_term():
    """Tests the edge case where number_of_terms is 1."""
    # If n=1, the loop runs 0 times.
    # AP starts with 1/first_term. Harmonic series has 1 term: 1 / (1/first_term) = first_term
    first_term = 4.0
    common_difference = 1.0
    number_of_terms = 1
    
    # Expected: 1 / (1/4) = 4.0
    result = sum_of_harmonic_progression(first_term, common_difference, number_of_terms)
    assert result == pytest.approx(4.0)

def test_sum_of_harmonic_progression_zero_difference():
    """Tests the case where common_difference is zero."""
    # If common_difference is 0, all terms in the AP are the same: 1/first_term
    # Harmonic series will have 'number_of_terms' identical terms: 1 / (1/first_term) = first_term
    first_term = 1.5
    common_difference = 0.0
    number_of_terms = 4
    
    # Expected: 4 * 1.5 = 6.0
    expected_value = 4 * 1.5
    result = sum_of_harmonic_progression(first_term, common_difference, number_of_terms)
    assert result == pytest.approx(expected_value)

def test_sum_of_harmonic_progression_negative_terms():
    """Tests behavior with negative first_term and common_difference."""
    # Test case: first_term = -1/2, common_difference = -1, number