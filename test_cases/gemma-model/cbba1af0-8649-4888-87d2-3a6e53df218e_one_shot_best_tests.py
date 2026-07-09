from __future__ import annotations
import pytest
from source_module import min_steps_to_one

def test_min_steps_to_one_example_10():
    """Tests the minimum steps for n=10, expected result is 3."""
    assert min_steps_to_one(10) == 3

def test_min_steps_to_one_example_15():
    """Tests the minimum steps for n=15, expected result is 4."""
    assert min_steps_to_one(15) == 4

def test_min_steps_to_one_example_6():
    """Tests the minimum steps for n=6, expected result is 2."""
    assert min_steps_to_one(6) == 2

def test_min_steps_to_one_base_case_one():
    """Tests the base case where n=1, expected result is 0."""
    assert min_steps_to_one(1) == 0

def test_min_steps_to_one_small_number_7():
    """Tests a small number, n=7. Path: 7 -> 6 -> 2 -> 1 (3 steps) or 7 -> 6 -> 3 -> 1 (3 steps)."""
    # 7 -> 6 (1) -> 2 (1) -> 1 (1) = 3 steps
    # 7 -> 6 (1) -> 3 (1) -> 1 (1) = 3 steps
    assert min_steps_to_one(7) == 3

def test_min_steps_to_one_power_of_two_8():
    """Tests a power of two, n=8. Path: 8 -> 4 -> 2 -> 1 (3 steps)."""
    assert min_steps_to_one(8) == 3

def test_min_steps_to_one_power_of_three_9():
    """Tests a power of three, n=9. Path: 9 -> 3 -> 1 (2 steps)."""
    assert min_steps_to_one(9) == 2

def test_min_steps_to_one_large_number_20():
    """Tests a slightly larger number, n=20. Expected path: 20 -> 10 -> 9 -> 3 -> 1 (4 steps)."""
    # 20 -> 10 (1) -> 9 (1) -> 3 (1) -> 1 (1) = 4 steps
    assert min_steps_to_one(20) == 4

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import min_steps_to_one

def test_min_steps_to_one_edge_case_zero():
    """
    Test case for the edge case where the input number is 0, expecting a ValueError.
    This tests the initial validation check.
    """
    with pytest.raises(ValueError) as excinfo:
        min_steps_to_one(0)
    assert "n must be greater than 0" in str(excinfo.value)

def test_min_steps_to_one_base_case_one():
    """
    Test case for the base case n=1, which should take 0 steps.
    This verifies the initialization table[1] = 0.
    """
    assert min_steps_to_one(1) == 0

def test_min_steps_to_one_small_number_7():
    """
    Test case for a small number (7) to ensure correct pathfinding.
    7 -> 6 -> 2 -> 1 (3 steps) or 7 -> 6 -> 3 -> 1 (3 steps)
    """
    # 7 -> 6 (1) -> 2 (1) -> 1 (1) = 3 steps
    # 7 -> 6 (1) -> 3 (1) -> 1 (1) = 3 steps
    assert min_steps_to_one(7) == 3

def test_min_steps_to_one_power_of_two_8():
    """
    Test case for a power of two (8).
    8 -> 4 -> 2 -> 1 (3 steps)
    """
    assert min_steps_to_one(8) == 3

def test_min_steps_to_one_power_of_three_9():
    """
    Test case for a power of three (9).
    9 -> 3 -> 1 (2 steps)
    """
    assert min_steps_to_one(9) == 2

def test_min_steps_to_one_example_10():
    """
    Test case matching the documented example n=10, expected result is 3.
    This verifies the main logic path for n=10.
    """
    assert min_steps_to_one(10) == 3

def test_min_steps_to_one_example_15():
    """
    Test case matching the documented example n=15, expected result is 4.
    This verifies the main logic path for n=15.
    """
    assert min_steps_to_one(15) == 4

def test_min_steps_to_one_example_6():
    """
    Test case matching the documented example n=6, expected result is 2.
    This verifies the main logic path for n=6.
    """
    assert min_steps_to_one(6) == 2

def test_min_steps_to_one_boundary_case_2():
    """
    Test case for a small number (2).
    2 -> 1 (1 step)
    """
    assert min_steps_to_one(2) == 1

def test_min_steps_to_one_boundary_case_3():
    """
    Test case for a small number (3).
    3 -> 1 (1 step)
    """
    assert min_steps_to_one(3) == 1

def test_min_steps_to_one_uncovered_path_for_coverage():
    """
    FIX: This test is added to ensure coverage for the loop logic, specifically
    the updates to table[i+1], table[i*2], and table[i*3].
    We test a number where division by 3 is a key step, e.g., 12.
    12 -> 4 (1) -> 2 (1) -> 1 (1) = 3 steps
    12 -> 6 (1) -> 2 (1) -> 1 (1) = 3 steps
    """
    assert min_steps_to_one(12) == 3