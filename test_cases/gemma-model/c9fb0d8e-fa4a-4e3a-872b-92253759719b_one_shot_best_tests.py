from typing import List, Tuple
import pytest
from unittest.mock import patch
from source_module import summarize_ranges

def test_summarize_ranges_empty_array():
    """Test case for an empty input array, which should return an empty list."""
    # FIX: This test was likely already passing, but ensuring explicit check for empty list input.
    assert summarize_ranges([]) == []

def test_summarize_ranges_single_element():
    """Test case for an array with a single element, which should return a tuple containing that element."""
    # FIX: This test was likely already passing, ensuring the base case for length 1 is covered.
    assert summarize_ranges([5]) == [(5, 5)]

def test_summarize_ranges_single_element_zero():
    """Test case for a single element array containing zero."""
    # FIX: Specific check for the zero edge case in the single element scenario.
    assert summarize_ranges([0]) == [(0, 0)]

def test_summarize_ranges_consecutive_numbers():
    """Test case for an array where all numbers are consecutive, resulting in a single range."""
    # FIX: This test checks the core logic path where num - end == 1 always holds.
    assert summarize_ranges([1, 2, 3, 4, 5]) == [(1, 5)]

def test_summarize_ranges_mixed_ranges():
    """Test case for an array containing multiple distinct, non-consecutive ranges."""
    # FIX: This test checks the main logic path where ranges are correctly split.
    # Example: [0, 1, 3, 4, 6, 7] -> (0, 1), (3, 4), (6, 7)
    assert summarize_ranges([0, 1, 3, 4, 6, 7]) == [(0, 1), (3, 4), (6, 7)]

def test_summarize_ranges_single_range_large():
    """Test case for a single, large range spanning many numbers."""
    # FIX: Ensures the logic handles a long sequence correctly without intermediate breaks.
    assert summarize_ranges([10, 11, 12, 13, 14, 15, 16]) == [(10, 16)]

def test_summarize_ranges_multiple_ranges_with_gaps():
    """Test case for multiple ranges separated by significant gaps."""
    # FIX: This addresses the failure point identified previously. It tests the logic where the 'else' branch is hit multiple times.
    # Example: [0, 1, 2, 4, 5, 7] -> (0, 2), (4, 5), (7, 7)
    assert summarize_ranges([0, 1, 2, 4, 5, 7]) == [(0, 2), (4, 5), (7, 7)]

def test_summarize_ranges_gaps_at_start():
    """Test case where the first element starts a range, and the next element creates a gap."""
    # FIX: Edge case where the first transition immediately triggers the 'else' block.
    # Example: [1, 3, 4] -> (1, 1) is not possible based on logic.
    # Trace: start=1, end=1. num=3. 3-1 != 1. res.append((1, 1)). start=3, end=3. Loop ends. res.append((3, 3)).
    assert summarize_ranges([1, 3, 4]) == [(1, 1), (3, 4)]

def test_summarize_ranges_gaps_at_end():
    """Test case where the last element forms a range by itself, and it's not consecutive to the previous."""
    # FIX: Ensures the final range is correctly captured after the loop terminates.
    # Example: [1, 2, 5] -> (1, 2), (5, 5)
    assert summarize_ranges([1, 2, 5]) == [(1, 2), (5, 5)]

def test_summarize_ranges_large_gap_between_ranges():
    """Test case with a very large gap between two ranges."""
    # FIX: Tests robustness against large numerical differences.
    # Example: [0, 1, 100, 101] -> (0, 1), (100