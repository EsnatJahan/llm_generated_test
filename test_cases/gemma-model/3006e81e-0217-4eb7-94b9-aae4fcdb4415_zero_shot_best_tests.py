from __future__ import annotations
from functools import lru_cache
import pytest
from source_module import knapsack

def test_knapsack_no_repetition_standard_case():
    """
    Tests the standard 0-1 Knapsack case where repetition is not allowed,
    matching the first doctest example.
    """
    cap = 50
    val = [60, 100, 120]
    w = [10, 20, 30]
    c = len(val)
    expected_value = 220
    result = knapsack(cap, w, val, c)
    assert result == expected_value

def test_knapsack_no_repetition_with_repetition_flag_true():
    """
    Tests the 0-N Knapsack case where repetition is allowed,
    matching the second doctest example.
    """
    cap = 50
    val = [60, 100, 120]
    w = [10, 20, 30]
    c = len(val)
    expected_value = 300
    result = knapsack(cap, w, val, c, True)
    assert result == expected_value

def test_knapsack_edge_case_zero_capacity():
    """
    Tests the scenario where the knapsack capacity is zero.
    Should return 0 regardless of items.
    """
    cap = 0
    val = [10, 20, 30]
    w = [10, 20, 30]
    c = len(val)
    expected_value = 0
    result = knapsack(cap, w, val, c)
    assert result == expected_value

def test_knapsack_edge_case_no_items():
    """
    Tests the scenario where the item lists are empty.
    Should return 0.
    """
    cap = 100
    val = []
    w = []
    c = len(val)
    expected_value = 0
    result = knapsack(cap, w, val, c)
    assert result == expected_value

def test_knapsack_item_too_heavy():
    """
    Tests a case where all items are heavier than the capacity,
    so no items can be taken.
    """
    cap = 5
    val = [10, 20, 30]
    w = [10, 20, 30]
    c = len(val)
    # Since weights[0] (10) > cap (5), the recursion should skip it and eventually return 0.
    expected_value = 0
    result = knapsack(cap, w, val, c)
    assert result == expected_value

def test_knapsack_single_item_fits():
    """
    Tests a simple case with a single item that fits.
    """
    cap = 20
    val = [100]
    w = [10]
    c = 1
    expected_value = 100
    result = knapsack(cap, w, val, c)
    assert result == expected_value

def test_knapsack_single_item_too_heavy():
    """
    Tests a simple case with a single item that is too heavy.
    """
    cap = 5
    val = [100]
    w = [10]
    c = 1
    expected_value = 0
    result = knapsack(cap, w, val, c)
    assert result == expected_value

def test_knapsack_repetition_allowed_multiple_small_items():
    """
    Tests the repetition allowed case with multiple small items that fit many times.
    (Based on doctest logic: 60*5 for weight 10*5 = 50)
    """
    cap = 50
    val = [60, 100]
    w = [10, 20]
    c = len(val)
    # Item 0 (w=10, v=60). Max repetitions: 50 // 10 = 5. Value: 60 * 5 = 300.
    # Item 1 (w=20, v=100). Max repetitions: 50 // 20 = 2. Value: 10