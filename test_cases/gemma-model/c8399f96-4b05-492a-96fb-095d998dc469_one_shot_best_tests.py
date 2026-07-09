import pytest
from source_module import sum_of_geometric_progression

def test_sum_of_geometric_progression_standard_case_ratio_greater_than_one():
    """Tests the standard case where first_term=1, common_ratio=2, num_of_terms=10."""
    expected = 1023.0
    result = sum_of_geometric_progression(1, 2, 10)
    assert result == expected

def test_sum_of_geometric_progression_standard_case_ratio_large():
    """Tests a case with a larger common ratio and fewer terms."""
    expected = 11111.0
    result = sum_of_geometric_progression(1, 10, 5)
    assert result == expected

def test_sum_of_geometric_progression_zero_first_term():
    """Tests when the first term is 0, the sum should always be 0."""
    expected = 0.0
    result = sum_of_geometric_progression(0, 2, 10)
    assert result == expected

def test_sum_of_geometric_progression_common_ratio_is_zero():
    """Tests the case where the common ratio is 0. The series is a, 0, 0, ..."""
    # Formula check: (a / (1 - 0)) * (1 - 0^n) = a * 1 = a
    expected = 1.0
    result = sum_of_geometric_progression(1, 0, 10)
    assert result == expected

def test_sum_of_geometric_progression_zero_terms():
    """Tests the edge case where num_of_terms is 0, expecting -0.0 based on doctest."""
    expected = -0.0
    result = sum_of_geometric_progression(1, 2, 0)
    assert result == expected

def test_sum_of_geometric_progression_negative_first_term():
    """Tests a case with a negative first term and positive ratio."""
    expected = -1023.0
    result = sum_of_geometric_progression(-1, 2, 10)
    assert result == expected

def test_sum_of_geometric_progression_negative_common_ratio():
    """Tests a case with a negative common ratio."""
    expected = -341.0
    result = sum_of_geometric_progression(1, -2, 10)
    assert result == expected

def test_sum_of_geometric_progression_negative_num_of_terms():
    """Tests the case where num_of_terms is negative, checking against doctest."""
    expected = -0.9990234375
    result = sum_of_geometric_progression(1, 2, -10)
    assert result == expected

def test_sum_of_geometric_progression_common_ratio_is_one():
    """Tests the specific branch where common_ratio is 1 (sum = n * a)."""
    # Formula check: num_of_terms * first_term
    result = sum_of_geometric_progression(5, 1, 7)
    assert result == 35.0