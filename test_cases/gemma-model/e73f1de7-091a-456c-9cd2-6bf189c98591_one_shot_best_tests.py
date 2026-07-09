from collections.abc import Sequence
import pytest
from source_module import assign_ranks, calculate_spearman_rank_correlation

def test_assign_ranks_example_one():
    """Tests assign_ranks with the first example from the docstring."""
    data = [3.2, 1.5, 4.0, 2.7, 5.1]
    expected = [3, 1, 4, 2, 5]
    assert assign_ranks(data) == expected

def test_assign_ranks_example_two():
    """Tests assign_ranks with the second example from the docstring."""
    data = [10.5, 8.1, 12.4, 9.3, 11.0]
    expected = [3, 1, 5, 2, 4]
    assert assign_ranks(data) == expected

def test_assign_ranks_already_ranked():
    """Tests assign_ranks when data is already in rank order (should result in ranks 1 to N)."""
    data = [1.0, 2.0, 3.0, 4.0]
    expected = [1, 2, 3, 4]
    assert assign_ranks(data) == expected

def test_assign_ranks_with_duplicates():
    """Tests assign_ranks when the input data contains duplicate values."""
    # Sorted unique values: 1.0, 2.0, 3.0, 4.0
    # Original indices: 0, 1, 2, 3
    # Data: [2.0, 1.0, 2.0, 3.0]
    # Ranked data (value, index): (1.0, 1), (2.0, 0), (2.0, 2), (3.0, 3)
    # Ranks: index 0 gets rank 2, index 1 gets rank 1, index 2 gets rank 3, index 3 gets rank 4
    data = [2.0, 1.0, 2.0, 3.0]
    expected = [2, 1, 3, 4]
    assert assign_ranks(data) == expected

def test_assign_ranks_single_element():
    """Tests assign_ranks with a single element."""
    data = [99.9]
    expected = [1]
    assert assign_ranks(data) == expected

def test_assign_ranks_empty_list():
    """Tests assign_ranks with an empty list."""
    data = []
    expected = []
    assert assign_ranks(data) == expected

def test_calculate_spearman_rank_correlation_perfect_negative():
    """Tests Spearman correlation for perfectly negatively correlated data (should be -1.0)."""
    x = [1, 2, 3, 4, 5]
    y = [5, 4, 3, 2, 1]
    expected = -1.0
    assert calculate_spearman_rank_correlation(x, y) == expected

def test_calculate_spearman_rank_correlation_perfect_positive():
    """Tests Spearman correlation for perfectly positively correlated data (should be 1.0)."""
    x = [1, 2, 3, 4, 5]
    y = [2, 4, 6, 8, 10]
    expected = 1.0
    assert calculate_spearman_rank_correlation(x, y) == expected

def test_calculate_spearman_rank_correlation_partial_correlation():
    """Tests Spearman correlation for a partially correlated dataset (expected 0.6)."""
    x = [1, 2, 3, 4, 5]
    y = [5, 1, 2, 9, 5]
    expected = 0.6
    # We use pytest.approx for floating point comparisons
    assert calculate_spearman_rank_correlation(x, y) == pytest.approx(expected)

def test_calculate_spearman_rank_correlation_different_lengths():
    """Tests Spearman correlation when input sequences have different lengths (should raise error due to zip/len logic, or handle based on implementation)."""
    # Based on implementation (n = len(variable_1)), if lengths differ, zip truncates.
    # We test behavior based on the implementation which relies on zip.