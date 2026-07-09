from dataclasses import dataclass
from operator import attrgetter
import pytest
from source_module import Item, fractional_cover

def test_item_ratio_calculation_standard():
    """Test the ratio property calculation for a standard item."""
    item = Item(10, 65)
    assert item.ratio == 6.5

def test_item_ratio_calculation_integer_result():
    """Test the ratio property calculation resulting in an integer value."""
    item = Item(20, 100)
    assert item.ratio == 5.0

def test_item_ratio_calculation_float_result():
    """Test the ratio property calculation resulting in a float value."""
    item = Item(30, 120)
    assert item.ratio == 4.0

def test_item_ratio_zero_weight():
    """Test ratio calculation when weight is zero (should handle division by zero if not guarded, but Item definition implies weight > 0 for practical use)."""
    # Based on the provided Item class, weight is int, so we test a case where weight is positive.
    # If weight could be 0, this test would need adjustment based on expected behavior (e.g., raising ZeroDivisionError or returning infinity).
    # Assuming standard positive weights based on context.
    item = Item(0, 100)
    # In Python, 100 / 0 raises ZeroDivisionError. We test what happens based on the implementation.
    with pytest.raises(ZeroDivisionError):
        _ = item.ratio

def test_fractional_cover_example_1():
    """Test fractional_cover with the first example from documentation."""
    items = [Item(10, 60), Item(20, 100), Item(30, 120)]
    capacity = 50
    expected_value = 240.0
    assert fractional_cover(items, capacity) == expected_value

def test_fractional_cover_example_2():
    """Test fractional_cover with the second example from documentation."""
    items = [Item(20, 100), Item(30, 120), Item(10, 60)]
    capacity = 25
    expected_value = 135.0
    assert fractional_cover(items, capacity) == expected_value

def test_fractional_cover_example_3():
    """Test fractional_cover with the third example from documentation."""
    items = [Item(10, 60), Item(20, 100), Item(30, 120)]
    capacity = 60
    expected_value = 280.0
    assert fractional_cover(items, capacity) == expected_value

def test_fractional_cover_example_4():
    """Test fractional_cover with the fourth example from documentation."""
    items = [Item(5, 30), Item(10, 60), Item(15, 90)]
    capacity = 30
    expected_value = 180.0
    assert fractional_cover(items, capacity) == expected_value

def test_fractional_cover_empty_items():
    """Test fractional_cover when the list of items is empty."""
    items = []
    capacity = 50
    expected_value = 0.0
    assert fractional_cover(items, capacity) == expected_value

def test_fractional_cover_capacity_zero():
    """Test fractional_cover when capacity is zero."""
    items = [Item(10, 60)]
    capacity = 0
    expected_value = 0.0
    assert fractional_cover(items, capacity) == expected_value

def test_fractional_cover_capacity_small_fit():
    """Test fractional_cover where capacity is less than the largest item weight."""
    items = [Item(10, 60)]
    capacity = 5
    # Ratio is 6.0. We take 5 weight, value = 5 * 6.0 = 30.0
    expected_value = 30.0
    assert fractional_cover(items, capacity) == expected_value

def test_fractional_cover_capacity_small_fraction():
    """Test fractional_cover where capacity is very small, resulting in a fraction of the item."""
    items = [Item(10, 60)]
    capacity = 1
    # Ratio is