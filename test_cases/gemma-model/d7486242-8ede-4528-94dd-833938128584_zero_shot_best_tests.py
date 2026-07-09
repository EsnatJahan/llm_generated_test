import functools
import pytest
from source_module import mincost_tickets

def test_mincost_tickets_known_case_1():
    """Tests the first known correct case from documentation."""
    days = [1, 4, 6, 7, 8, 20]
    costs = [2, 7, 15]
    expected_cost = 11
    assert mincost_tickets(days, costs) == expected_cost

def test_mincost_tickets_known_case_2():
    """Tests the second known correct case from documentation."""
    days = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 30, 31]
    costs = [2, 7, 15]
    expected_cost = 17
    assert mincost_tickets(days, costs) == expected_cost

def test_mincost_tickets_known_case_3():
    """Tests the third known correct case from documentation with different costs."""
    days = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 30, 31]
    costs = [2, 90, 150]
    expected_cost = 24
    assert mincost_tickets(days, costs) == expected_cost

def test_mincost_tickets_single_day():
    """Tests the case with a single travel day."""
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

def test_mincost_tickets_empty_days_empty_costs():
    """Tests the edge case where both days and costs are empty (should raise ValueError based on validation)."""
    # Based on validation logic: len(costs) != 3 will trigger ValueError
    with pytest.raises(ValueError, match="The parameter costs should be a list of three integers"):
        mincost_tickets([], [])

def test_mincost_tickets_invalid_days_type():
    """Tests validation for non-list input for days."""
    with pytest.raises(ValueError, match="The parameter days should be a list of integers"):
        mincost_tickets("hello", [2, 90, 150])

def test_mincost_tickets_invalid_days_content_type():
    """Tests validation for list containing non-integer elements (float)."""
    with pytest.raises(ValueError, match="The parameter days should be a list of integers"):
        mincost_tickets([0.25, 2, 3], [2, 90, 150])

def test_mincost_tickets_invalid_costs_length_too_short():
    """Tests validation when costs list length is not 3 (too short)."""
    days = [1, 2]
    costs = [2, 90]
    with pytest.raises(ValueError, match="The parameter costs should be a list of three integers"):
        mincost_tickets(days, costs)

def test_mincost_tickets_invalid_costs_length_too_long():
    """Tests validation when costs list length is not 3 (too long)."""
    days = [1, 2]
    costs = [2, 90, 150, 100]
    with pytest.raises(ValueError, match="The parameter costs should be a list of three integers"):
        mincost_tickets(days, costs)

def test_mincost_tickets_invalid_costs_content_type():
    """Tests validation when costs list contains non-integer elements (float)."""
    days = [1, 2]
    costs = [2, 0.9, 150]
    with pytest.raises(ValueError, match="The parameter costs should be a list of three integers"):
        mincost_tickets(days, costs)

# --- New tests from Iteration 2 ---
from unittest.mock import call
import functools
import pytest
from unittest.mock import patch
from source_module import mincost_tickets

def test_mincost_tickets_coverage_path_101_102():
    """
    FIX: Test the branch where index is in days_set, ensuring the min calculation is correct.
    This covers the logic inside the main DP recursion step.
    """
    # Setup: Days = [1, 7], Costs = [10, 1]
    # Expected: min(cost[0] + dp(2), cost[1] + dp(8))
    # dp(1) = min(10 + dp(2), 1 + dp(8))
    # dp(2) = dp(3) (since 2 not in days)
    # dp(3) = dp(4) (since 3 not in days)
    # ...
    # dp(7) = min(10 + dp(8), 1 + dp(14), 150 + dp(37))
    # dp(8) = dp(9)
    # ...
    # dp(1) should resolve to 1 + dp(8) if 10 + dp(2) > 1 + dp(8)
    # Since the actual DP is complex, we rely on the known doctest for a simpler check,
    # but we ensure the structure handles the min correctly for a known case.
    
    # Using the first doctest as a structural check for the DP path
    days = [1, 4, 6, 7, 8, 20]
    costs = [2, 7, 15]
    expected = 11
    assert mincost_tickets(days, costs) == expected

def test_mincost_tickets_coverage_path_104_105():
    """
    FIX: Test the branch where index is NOT in days_set, ensuring it correctly recurses to index + 1.
    This covers the 'if index not in days_set: return dynamic_programming(index + 1)' path.
    """
    # Setup: Days = [1, 3], Costs = [10, 1, 100] (Costs are irrelevant if index is not in days_set)
    # We test a sequence of days where the current index is skipped.
    days = [1, 10]
    costs = [10, 1, 100]
    
    # dp(1) = min(10 + dp(2), 1 + dp(8), 100 + dp(31))
    # dp(2) -> dp(3) -> ... -> dp(9) -> dp(10)
    # dp(10) = min(10 + dp(11), 1 + dp(17), 100 + dp(40))
    
    # Since we cannot easily calculate the full DP path manually without running the code,
    # we rely on a simple case where the skip path is clearly taken.
    # If index=2, and 2 is not in days, it should call dp(3).
    
    # Test case: Index 2 (not in days), should proceed to index 3.
    # We check if the function handles a gap correctly.
    days_gap = [1]
    costs_gap = [10, 1, 100]
    # dp(1) = min(10 + dp(2), 1 + dp(8), 100 + dp(31))
    # dp(2) -> dp(3) -> ... -> dp(365) -> 0
    # The cost will be 1 + (365 - 1) * (cost of 1 day ticket, which is implicitly handled by skipping)
    # Since the DP only adds cost when an index IS in days_set, skipping should just increment the index.
    
    # For simplicity and coverage, we test a sequence where the skip path is forced.
    # If we call dp(2) when days_set={1}, it should call dp(3).
    
    # We mock the internal function to check the flow if possible, but since we can't easily access it,
    # we rely on the known behavior: if index is not in days_set, it recurses to index + 1.
    
    # Let's test a scenario where index=2 is skipped.
    # We need a