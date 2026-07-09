import pytest
from source_module import sum_of_geometric_progression

def test_sum_geometric_progression_standard_case_ratio_greater_than_one():
    """Test the standard case where first_term=1, common_ratio=2, num_of_terms=10."""
    expected = 1023.0
    result = sum_of_geometric_progression(1, 2, 10)
    assert result == expected

def test_sum_geometric_progression_ratio_greater_than_one_different_terms():
    """Test another standard case: first_term=1, common_ratio=10, num_of_terms=5."""
    expected = 11111.0
    result = sum_of_geometric_progression(1, 10, 5)
    assert result == expected

def test_sum_geometric_progression_zero_first_term():
    """Test case where the first term is 0, the sum should be 0 regardless of other parameters."""
    expected = 0.0
    result = sum_of_geometric_progression(0, 2, 10)
    assert result == expected

def test_sum_geometric_progression_common_ratio_is_zero():
    """Test case where the common ratio is 0. The series is a, 0, 0, ... Sum should be first_term."""
    # Formula check: (first_term / (1 - 0)) * (1 - 0**num_of_terms) = first_term * 1 = first_term
    expected = 1.0
    result = sum_of_geometric_progression(1, 0, 10)
    assert result == expected

def test_sum_geometric_progression_zero_terms():
    """Test edge case where num_of_terms is 0. Expected result is -0.0 based on doctest."""
    expected = -0.0
    result = sum_of_geometric_progression(1, 2, 0)
    assert result == expected

def test_sum_geometric_progression_negative_first_term():
    """Test case with a negative first term and positive common ratio."""
    expected = -1023.0
    result = sum_of_geometric_progression(-1, 2, 10)
    assert result == expected

def test_sum_geometric_progression_negative_common_ratio():
    """Test case with a negative common ratio (alternating signs)."""
    expected = -341.0
    result = sum_of_geometric_progression(1, -2, 10)
    assert result == expected

def test_sum_geometric_progression_negative_num_of_terms():
    """Test case where num_of_terms is negative. Based on doctest, this results in a specific float."""
    expected = -0.9990234375
    result = sum_of_geometric_progression(1, 2, -10)
    assert result == expected

def test_sum_geometric_progression_common_ratio_is_one():
    """Test the special case where common_ratio is 1. Sum should be num_of_terms * first_term."""
    # Formula check: num_of_terms * first_term
    expected = 5 * 3  # Test with first_term=3, ratio=1, terms=5
    result = sum_of_geometric_progression(3, 1, 5)
    assert result == expected

def test_sum_geometric_progression_common_ratio_is_one_zero_terms():
    """Test the special case where common_ratio is 1 and num_of_terms is 0."""
    # Formula check: 0 * first_term = 0
    expected = 0.0
    result = sum_of_geometric_progression(100, 1, 0)
    assert result == expected