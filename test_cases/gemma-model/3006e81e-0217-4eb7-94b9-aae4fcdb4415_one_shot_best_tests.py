from __future__ import annotations
from functools import lru_cache
import pytest
from source_module import knapsack

def test_knapsack_no_repetition_standard_case():
    """Tests the knapsack function with no repetition allowed, matching the doctest example."""
    capacity = 50
    values = [60, 100, 120]
    weights = [10, 20, 30]
    counter = len(values)
    expected_value = 220
    result = knapsack(capacity, weights, values, counter, allow_repetition=False)
    assert result == expected_value

def test_knapsack_with_repetition_standard_case():
    """Tests the knapsack function with repetition allowed, matching the doctest example."""
    capacity = 50
    values = [60, 100, 120]
    weights = [10, 20, 30]
    counter = len(values)
    expected_value = 300
    result = knapsack(capacity, weights, values, counter, allow_repetition=True)
    assert result == expected_value

def test_knapsack_capacity_zero():
    """Tests the knapsack function when capacity is zero, expecting zero value."""
    capacity = 0
    values = [10, 20, 30]
    weights = [1, 2, 3]
    counter = len(values)
    expected_value = 0
    result = knapsack(capacity, weights, values, counter, allow_repetition=False)
    assert result == expected_value

def test_knapsack_no_items():
    """Tests the knapsack function when there are no items, expecting zero value."""
    capacity = 100
    values = []
    weights = []
    counter = 0
    expected_value = 0
    result = knapsack(capacity, weights, values, counter, allow_repetition=False)
    assert result == expected_value

def test_knapsack_item_too_heavy():
    """Tests a case where all items are heavier than the capacity, expecting zero value."""
    capacity = 5
    values = [10, 20, 30]
    weights = [6, 7, 8]
    counter = len(values)
    expected_value = 0
    result = knapsack(capacity, weights, values, counter, allow_repetition=False)
    assert result == expected_value

def test_knapsack_single_item_fits():
    """Tests a case with a single item that fits within capacity."""
    capacity = 20
    values = [100]
    weights = [15]
    counter = 1
    expected_value = 100
    result = knapsack(capacity, weights, values, counter, allow_repetition=False)
    assert result == expected_value

def test_knapsack_single_item_too_heavy():
    """Tests a case with a single item that is too heavy for capacity."""
    capacity = 10
    values = [100]
    weights = [11]
    counter = 1
    expected_value = 0
    result = knapsack(capacity, weights, values, counter, allow_repetition=False)
    assert result == expected_value

def test_knapsack_repetition_only_item_fits():
    """Tests repetition allowed where only one item fits multiple times."""
    capacity = 30
    values = [10]
    weights = [10]
    counter = 1
    # Capacity 30 / Weight 10 = 3 times. Value = 10 * 3 = 30
    expected_value = 30
    result = knapsack(capacity, weights, values, counter, allow_repetition=True)
    assert result == expected_value

def test_knapsack_repetition_multiple_items_allowed():
    """Tests repetition allowed with multiple items, ensuring optimal selection."""
    capacity = 50
    values = [60, 100, 120]
    weights = [10, 20, 30]
    counter = len(values)
    # Optimal: 60*5 (weight 50) = 300. (Matches doctest)
    expected_value = 300