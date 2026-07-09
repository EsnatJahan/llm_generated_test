import pytest
from source_module import Item, get_maximum_value

def test_get_maximum_value_example_case():
    """Tests the provided example case for the knapsack problem."""
    items = [
        Item(value=60, weight=5),
        Item(value=50, weight=3),
        Item(value=70, weight=4),
        Item(value=30, weight=2)
    ]
    capacity = 5
    # Expected result: 80 (items valued 50 and 30 can both be fit: weight 3 + 2 = 5)
    assert get_maximum_value(items, capacity) == 80

def test_get_maximum_value_simple_case():
    """Tests a simple case with a few items and capacity."""
    items = [
        Item(value=10, weight=2),
        Item(value=5, weight=3)
    ]
    capacity = 5
    # Options:
    # 1. Take item 1 (10, weight 2). Remaining capacity 3. Take item 2 (5, weight 3). Total value = 15.
    # 2. Take item 2 (5, weight 3). Remaining capacity 2. Cannot take item 1. Total value = 5.
    # 3. Take item 1 only. Value = 10.
    # Max value should be 15.
    assert get_maximum_value(items, capacity) == 15

def test_get_maximum_value_capacity_zero():
    """Tests the edge case where the knapsack capacity is zero."""
    items = [
        Item(value=10, weight=2),
        Item(value=5, weight=3)
    ]
    capacity = 0
    # If capacity is 0, no items can be taken. dp array size is 1 (index 0).
    assert get_maximum_value(items, capacity) == 0

def test_get_maximum_value_no_items():
    """Tests the edge case where the list of items is empty."""
    items = []
    capacity = 10
    assert get_maximum_value(items, capacity) == 0

def test_get_maximum_value_capacity_large():
    """Tests a case with a larger capacity."""
    items = [
        Item(value=100, weight=10),
        Item(value=150, weight=20),
        Item(value=200, weight=30)
    ]
    capacity = 50
    # Options:
    # 1. Item 1 (100, w=10). Remaining 40.
    # 2. Item 2 (150, w=20). Remaining 20.
    # 3. Item 3 (200, w=30). Remaining 20.
    # Best combination: Item 1 (100) + Item 2 (150) -> Weight 30, Value 250.
    # Or Item 1 (100) + Item 3 (200) -> Weight 40, Value 300. (This is better)
    # Or Item 2 (150) + Item 3 (200) -> Weight 50, Value 350. (This is the best)
    assert get_maximum_value(items, capacity) == 350

def test_get_maximum_value_item_weight_equals_capacity():
    """Tests a case where an item's weight exactly matches the capacity."""
    items = [
        Item(value=100, weight=10),
        Item(value=50, weight=10)
    ]
    capacity = 10
    # Should pick the item with max value among those fitting exactly.
    # Item 1 (100) vs Item 2 (50). Max is 100.
    assert get_maximum_value(items, capacity) == 100

def test_get_maximum_value_item_weight_exceeds_capacity():
    """Tests that items heavier than capacity are correctly ignored."""
    items = [
        Item(value=100, weight=11),
        Item(value=50, weight=5)
    ]