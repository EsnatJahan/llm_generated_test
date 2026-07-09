from __future__ import annotations
import pytest
from source_module import fractional_knapsack

def test_fractional_knapsack_doc_test_case_1():
    """Tests the first doctest case for fractional_knapsack."""
    value = [1, 3, 5, 7, 9]
    weight = [0.9, 0.7, 0.5, 0.3, 0.1]
    expected_value = (25.0, [1.0, 1.0, 1.0, 1.0, 1.0])
    result = fractional_knapsack(value, weight, 5)
    assert result == expected_value

def test_fractional_knapsack_doc_test_case_2():
    """Tests the second doctest case for fractional_knapsack."""
    value = [1, 3, 5, 7, 9]
    weight = [0.9, 0.7, 0.5, 0.3, 0.1]
    expected_value = (25.0, [1.0, 1.0, 1.0, 1.0, 1.0])
    result = fractional_knapsack(value, weight, 15)
    assert result == expected_value

def test_fractional_knapsack_doc_test_case_3():
    """Tests the third doctest case for fractional_knapsack."""
    value = [1, 3, 5, 7, 9]
    weight = [0.9, 0.7, 0.5, 0.3, 0.1]
    expected_value = (25.0, [1.0, 1.0, 1.0, 1.0, 1.0])
    result = fractional_knapsack(value, weight, 25)
    assert result == expected_value

def test_fractional_knapsack_doc_test_case_4():
    """Tests the fourth doctest case for fractional_knapsack."""
    value = [1, 3, 5, 7, 9]
    weight = [0.9, 0.7, 0.5, 0.3, 0.1]
    expected_value = (25.0, [1.0, 1.0, 1.0, 1.0, 1.0])
    result = fractional_knapsack(value, weight, 26)
    assert result == expected_value

def test_fractional_knapsack_negative_capacity_edge_case():
    """Tests the edge case where capacity is negative."""
    value = [1, 3, 5, 7, 9]
    weight = [0.9, 0.7, 0.5, 0.3, 0.1]
    # Based on doctest: fractional_knapsack(value, weight, -1) -> (-90.0, [0, 0, 0, 0, -10.0])
    expected_value = (-90.0, [0.0, 0.0, 0.0, 0.0, -10.0])
    result = fractional_knapsack(value, weight, -1)
    assert result == expected_value

def test_fractional_knapsack_different_value_and_capacity():
    """Tests the case where value is provided and weights are not."""
    value = [1, 3, 5, 7]
    weight = [0.9, 0.7, 0.5, 0.3]
    capacity = 30
    # Ratios: 1/0.9=1.11, 3/0.7=4.28, 5/0.5=10.0, 7/0.3=23.33
    # Sorted indices (by ratio descending): 3 (ratio 23.33), 2 (ratio 10.0), 0 (ratio 1.11), 1 (ratio 4.28) -> Wait, re-check ratios:
    # Ratios: [1/0.9, 3/0.7, 5/0.5, 7/0.3] = [1.11, 4.28, 10.0, 23.33]