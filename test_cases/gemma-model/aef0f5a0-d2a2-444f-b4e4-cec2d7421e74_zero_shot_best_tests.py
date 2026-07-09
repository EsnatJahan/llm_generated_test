from __future__ import annotations
import pytest
from source_module import fractional_knapsack

def test_fractional_knapsack_basic_case_small_capacity():
    """Tests the fractional knapsack with a small positive capacity based on doctest."""
    value = [1, 3, 5, 7, 9]
    weight = [0.9, 0.7, 0.5, 0.3, 0.1]
    capacity = 5
    expected = (25.0, [1.0, 1.0, 1.0, 1.0, 1.0])
    assert fractional_knapsack(value, weight, capacity) == expected

def test_fractional_knapsack_large_capacity_fully_filled():
    """Tests the fractional knapsack when capacity is large enough to take all items."""
    value = [1, 3, 5, 7, 9]
    weight = [0.9, 0.7, 0.5, 0.3, 0.1]
    capacity = 25
    expected = (25.0, [1.0, 1.0, 1.0, 1.0, 1.0])
    assert fractional_knapsack(value, weight, capacity) == expected

def test_fractional_knapsack_capacity_just_enough():
    """Tests the fractional knapsack when capacity is just enough to take all items."""
    value = [1, 3, 5, 7]
    weight = [0.9, 0.7, 0.5, 0.3]
    capacity = 30
    # Based on doctest: fractional_knapsack([1, 3, 5, 7], weight, 30) -> (16, [1, 1, 1, 1])
    expected = (16.0, [1.0, 1.0, 1.0, 1.0])
    assert fractional_knapsack([1, 3, 5, 7], weight, capacity) == expected

def test_fractional_knapsack_capacity_exceeds_total_weight():
    """Tests the fractional knapsack when capacity exceeds the total weight of items."""
    value = [1, 3, 5, 7, 9]
    weight = [0.9, 0.7, 0.5, 0.3, 0.1]
    capacity = 30
    # Based on doctest: fractional_knapsack(value, [0.9, 0.7, 0.5, 0.3, 0.1], 30) -> (25, [1, 1, 1, 1, 1])
    expected = (25.0, [1.0, 1.0, 1.0, 1.0, 1.0])
    assert fractional_knapsack(value, weight, capacity) == expected

def test_fractional_knapsack_negative_capacity():
    """Tests the edge case where capacity is negative, expecting specific behavior from doctest."""
    value = [1, 3, 5, 7, 9]
    weight = [0.9, 0.7, 0.5, 0.3, 0.1]
    capacity = -1
    # Based on doctest: fractional_knapsack(value, weight, -1) -> (-90.0, [0, 0, 0, 0, -10.0])
    expected = (-90.0, [0.0, 0.0, 0.0, 0.0, -10.0])
    assert fractional_knapsack(value, weight, capacity) == expected

def test_fractional_knapsack_empty_inputs():
    """Tests the edge case where value and weight lists are empty."""
    value = []
    weight = []
    capacity = 30
    # Based on doctest: fractional_knapsack([], [], 30) -> (0, [])
    expected = (0.0, [])
    assert fractional_knapsack(value, weight, capacity) == expected

def test_fractional_knapsack_zero_capacity():
    """Tests the case where capacity is zero."""
    value = [1, 3, 5]
    weight = [0.1, 0.2, 0.3]