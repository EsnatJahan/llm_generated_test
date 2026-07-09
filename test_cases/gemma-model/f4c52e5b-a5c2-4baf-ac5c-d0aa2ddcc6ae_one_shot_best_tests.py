from dataclasses import dataclass
from operator import attrgetter
import pytest
from source_module import Item, fractional_cover

def test_item_ratio_calculation_example_1():
    """Tests the ratio property for Item(10, 65)."""
    item = Item(weight=10, value=65)
    assert item.ratio == 6.5

def test_item_ratio_calculation_example_2():
    """Tests the ratio property for Item(20, 100)."""
    item = Item(weight=20, value=100)
    assert item.ratio == 5.0

def test_item_ratio_calculation_example_3():
    """Tests the ratio property for Item(30, 120)."""
    item = Item(weight=30, value=120)
    assert item.ratio == 4.0

def test_fractional_cover_known_case_1():
    """Tests fractional_cover with the first example case."""
    items = [Item(weight=10, value=60), Item(weight=20, value=100), Item(weight=30, value=120)]
    capacity = 50
    expected_value = 240.0
    assert fractional_cover(items, capacity) == pytest.approx(expected_value)

def test_fractional_cover_known_case_2():
    """Tests fractional_cover with the second example case."""
    items = [Item(weight=20, value=100), Item(weight=30, value=120), Item(weight=10, value=60)]
    capacity = 25
    expected_value = 135.0
    assert fractional_cover(items, capacity) == pytest.approx(expected_value)

def test_fractional_cover_known_case_3():
    """Tests fractional_cover with the third example case."""
    items = [Item(weight=10, value=60), Item(weight=20, value=100), Item(weight=30, value=120)]
    capacity = 60
    expected_value = 280.0
    assert fractional_cover(items, capacity) == pytest.approx(expected_value)

def test_fractional_cover_known_case_4():
    """Tests fractional_cover with the fourth example case."""
    items = [Item(weight=5, value=30), Item(weight=10, value=60), Item(weight=15, value=90)]
    capacity = 30
    expected_value = 180.0
    assert fractional_cover(items, capacity) == pytest.approx(expected_value)

def test_fractional_cover_empty_items():
    """Tests fractional_cover when the list of items is empty."""
    items = []
    capacity = 50
    expected_value = 0.0
    assert fractional_cover(items, capacity) == pytest.approx(expected_value)

def test_fractional_cover_zero_capacity():
    """Tests fractional_cover when capacity is zero."""
    items = [Item(weight=10, value=60)]
    capacity = 0
    expected_value = 0.0
    assert fractional_cover(items, capacity) == pytest.approx(expected_value)

def test_fractional_cover_single_item_fits_partially():
    """Tests fractional_cover where capacity is less than the item's weight."""
    items = [Item(weight=10, value=60)]
    capacity = 5
    # Ratio is 6.0. Value = 5 * 6.0 = 30.0
    expected_value = 30.0
    assert fractional_cover(items, capacity) == pytest.approx(expected_value)

def test_fractional_cover_single_item_fits_fully():
    """Tests fractional_cover where capacity is greater than or equal to the item's weight."""
    items = [Item(weight=10, value=60)]
    capacity = 10
    # Value = 10 * 6.0 = 60.0
    expected_value = 60.0
    assert fractional_cover(items, capacity) == pytest.approx(expected_value)