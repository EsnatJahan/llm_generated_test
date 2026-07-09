import functools
import pytest
from source_module import mincost_tickets

def test_mincost_tickets_known_case_1():
    """Tests the first known correct value case."""
    days = [1, 4, 6, 7, 8, 20]
    costs = [2, 7, 15]
    expected_cost = 11
    assert mincost_tickets(days, costs) == expected_cost

def test_mincost_tickets_known_case_2():
    """Tests the second known correct value case."""
    days = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 30, 31]
    costs = [2, 7, 15]
    expected_cost = 17
    assert mincost_tickets(days, costs) == expected_cost

def test_mincost_tickets_known_case_3():
    """Tests the third known correct value case with different costs."""
    days = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 30, 31]
    costs = [2, 90, 150]
    expected_cost = 24
    assert mincost_tickets(days, costs) == expected_cost

def test_mincost_tickets_single_day():
    """Tests the case with only one required day."""
    days = [2]
    costs = [2, 90, 150]
    expected_cost = 2
    assert mincost_tickets(days, costs) == expected_cost

def test_mincost_tickets_empty_days():
    """Tests the edge case where the list of days is empty."""
    days = []
    costs = [2, 90, 150]
    expected_cost = 0
    assert mincost_tickets(days, costs) == expected_cost

def test_mincost_tickets_empty_costs_raises_error():
    """Tests that an empty costs list raises a ValueError."""
    days = [1]
    costs = []
    with pytest.raises(ValueError, match="The parameter costs should be a list of three integers"):
        mincost_tickets(days, costs)

def test_mincost_tickets_incorrect_cost_length_raises_error():
    """Tests that a costs list with incorrect length raises a ValueError."""
    days = [1]
    costs = [2, 90]
    with pytest.raises(ValueError, match="The parameter costs should be a list of three integers"):
        mincost_tickets(days, costs)

def test_mincost_tickets_non_integer_days_raises_error():
    """Tests that non-integer elements in days raise a ValueError."""
    days = [1, 2.5]
    costs = [2, 90, 150]
    with pytest.raises(ValueError, match="The parameter days should be a list of integers"):
        mincost_tickets(days, costs)

def test_mincost_tickets_negative_day_raises_error():
    """Tests that negative days raise a ValueError."""
    days = [-1, 2, 3]
    costs = [2, 90, 150]
    with pytest.raises(ValueError, match="All days elements should be greater than 0"):
        mincost_tickets(days, costs)

def test_mincost_tickets_day_too_large_raises_error():
    """Tests that a day >= 366 raises a ValueError."""
    days = [2, 367]
    costs = [2, 90, 150]
    with pytest.raises(ValueError, match="All days elements should be less than 366"):
        mincost_tickets(days, costs)

def test_mincost_tickets_zero_day_raises_error():
    """Tests that a day equal to 0 raises a ValueError."""
    days = [0, 2, 3]
    costs = [2, 90, 150]
    with pytest.raises(ValueError, match="All days elements should be greater than 0"):
        mincost_tickets(days, costs)