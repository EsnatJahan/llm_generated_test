import pytest
from source_module import Item, get_maximum_value

def test_get_maximum_value_example_case():
    """
    Tests the example case provided in the docstring.
    capacity = 5, items(value, weight) = [(60, 5), (50, 3), (70, 4), (30, 2)]
    Expected result is 80 (items valued 50 and 30 can both be fit in the knapsack).
    """
    items = [
        Item(value=60, weight=5),
        Item(value=50, weight=3),
        Item(value=70, weight=4),
        Item(value=30, weight=2)
    ]
    capacity = 5
    # Possible combinations:
    # Item 1 (60, 5) -> Value 60
    # Item 2 (50, 3) + Item 4 (30, 2) -> Weight 5, Value 80
    # Item 3 (70, 4) -> Value 70
    # Max value is 80
    expected_value = 80
    assert get_maximum_value(items, capacity) == expected_value

def test_get_maximum_value_empty_items():
    """
    Tests the case where the list of items is empty.
    The maximum value should be 0 for any capacity.
    """
    items = []
    capacity = 10
    expected_value = 0
    assert get_maximum_value(items, capacity) == expected_value

def test_get_maximum_value_zero_capacity():
    """
    Tests the edge case where the knapsack capacity is 0.
    The maximum value should be 0.
    """
    items = [
        Item(value=10, weight=1),
        Item(value=20, weight=2)
    ]
    capacity = 0
    expected_value = 0
    assert get_maximum_value(items, capacity) == expected_value

def test_get_maximum_value_capacity_zero_but_items_exist():
    """
    Tests the case where capacity is 0 but items exist.
    The maximum value should still be 0.
    """
    items = [
        Item(value=10, weight=1),
        Item(value=20, weight=2)
    ]
    capacity = 0
    expected_value = 0
    assert get_maximum_value(items, capacity) == expected_value

def test_get_maximum_value_single_item_fits():
    """
    Tests a case where only one item fits perfectly.
    """
    items = [
        Item(value=100, weight=5)
    ]
    capacity = 5
    expected_value = 100
    assert get_maximum_value(items, capacity) == expected_value

def test_get_maximum_value_single_item_too_heavy():
    """
    Tests a case where a single item is too heavy for the capacity.
    """
    items = [
        Item(value=100, weight=6)
    ]
    capacity = 5
    expected_value = 0
    assert get_maximum_value(items, capacity) == expected_value

def test_get_maximum_value_multiple_items_no_overlap():
    """
    Tests a case where multiple items can fit without overlap, maximizing value.
    Capacity 7. Items: (10, 3), (10, 4). Max value should be 20 (taking one item).
    """
    items = [
        Item(value=10, weight=3),
        Item(value=10, weight=4)
    ]
    capacity = 7
    # Option 1: Item 1 (W=3, V=10). Remaining capacity 4. Cannot fit Item 2 (W=4). Total 10.
    # Option 2: Item 2 (W=4, V=10). Remaining capacity 3. Cannot fit Item 1 (W=3). Total 10.
    # Option 3: Neither. Total 0.
    # Wait, the DP formulation should find the best.
    # dp size 8 (0 to 7)
    # Item