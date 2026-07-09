from collections.abc import Sequence
import pytest
from source_module import assign_ranks, calculate_spearman_rank_correlation

def test_assign_ranks_example_one():
    """Tests assign_ranks with the first example provided in the docstring."""
    data = [3.2, 1.5, 4.0, 2.7, 5.1]
    expected = [3, 1, 4, 2, 5]
    assert assign_ranks(data) == expected

def test_assign_ranks_example_two():
    """Tests assign_ranks with the second example provided in the docstring."""
    data = [10.5, 8.1, 12.4, 9.3, 11.0]
    expected = [3, 1, 5, 2, 4]
    assert assign_ranks(data) == expected

def test_assign_ranks_already_ranked():
    """Tests assign_ranks when data is already in sorted order (to check ranking logic)."""
    # If data is [1.0, 2.0, 3.0], ranks should be [1, 2, 3]
    data = [1.0, 2.0, 3.0]
    expected = [1, 2, 3]
    assert assign_ranks(data) == expected

def test_assign_ranks_with_duplicates():
    """Tests assign_ranks when the input data contains duplicate values."""
    # Data: [10.0, 5.0, 10.0]
    # Sorted (value, index): [(5.0, 1), (10.0, 0), (10.0, 2)]
    # Ranks: Index 0 gets rank 2, Index 1 gets rank 1, Index 2 gets rank 3
    data = [10.0, 5.0, 10.0]
    expected = [2, 1, 3]
    assert assign_ranks(data) == expected

def test_assign_ranks_single_element():
    """Tests assign_ranks with a single element list."""
    data = [42.0]
    expected = [1]
    assert assign_ranks(data) == expected

def test_assign_ranks_empty_list():
    """Tests assign_ranks with an empty list."""
    data = []
    expected = []
    assert assign_ranks(data) == expected

def test_calculate_spearman_rank_correlation_perfect_negative():
    """Tests calculate_spearman_rank_correlation for a perfect negative correlation (-1.0)."""
    x = [1, 2, 3, 4, 5]
    y = [5, 4, 3, 2, 1]
    expected = -1.0
    result = calculate_spearman_rank_correlation(x, y)
    assert result == expected

def test_calculate_spearman_rank_correlation_perfect_positive():
    """Tests calculate_spearman_rank_correlation for a perfect positive correlation (1.0)."""
    x = [1, 2, 3, 4, 5]
    y = [2, 4, 6, 8, 10]
    expected = 1.0
    result = calculate_spearman_rank_correlation(x, y)
    assert result == expected

def test_calculate_spearman_rank_correlation_partial_correlation():
    """Tests calculate_spearman_rank_correlation with a known partial correlation (0.6)."""
    x = [1, 2, 3, 4, 5]
    y = [5, 1, 2, 9, 5]
    expected = 0.6
    result = calculate_spearman_rank_correlation(x, y)
    # Use pytest.approx for floating point comparisons
    assert result == pytest.approx(expected)

def test_calculate_spearman_rank_correlation_zero_correlation():
    """Tests calculate_spearman_rank_correlation for zero correlation (e.g., uncorrelated data)."""
    # X: [1, 2, 3, 4, 5] -> Ranks: [1, 2, 3, 4, 5]
    # Y: [1, 3, 5, 2, 4] ->