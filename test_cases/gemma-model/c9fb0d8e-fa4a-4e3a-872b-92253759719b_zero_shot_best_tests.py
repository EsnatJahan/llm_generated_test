from typing import List, Tuple
import pytest
from source_module import summarize_ranges

def test_summarize_ranges_empty_array():
    """Test case for an empty input array."""
    array = []
    expected = []
    assert summarize_ranges(array) == expected

def test_summarize_ranges_single_element():
    """Test case for an array with a single element."""
    array = [5]
    expected = [(5, 5)]
    assert summarize_ranges(array) == expected

def test_summarize_ranges_example_case():
    """Test case based on the example provided in the docstring."""
    array = [0, 1, 2, 4, 5, 7]
    # Expected: [(0, 2), (4, 5), (7, 7)]
    expected = [(0, 2), (4, 5), (7, 7)]
    assert summarize_ranges(array) == expected

def test_summarize_ranges_all_consecutive():
    """Test case where all elements are consecutive."""
    array = [1, 2, 3, 4, 5]
    expected = [(1, 5)]
    assert summarize_ranges(array) == expected

def test_summarize_ranges_single_range_large():
    """Test case where the entire array forms a single range."""
    array = [10, 11, 12, 13]
    expected = [(10, 13)]
    assert summarize_ranges(array) == expected

def test_summarize_ranges_multiple_small_ranges():
    """Test case with several small, separate ranges."""
    array = [1, 2, 4, 5, 7, 8]
    # Expected: [(1, 2), (4, 5), (7, 8)]
    expected = [(1, 2), (4, 5), (7, 8)]
    assert summarize_ranges(array) == expected

def test_summarize_ranges_with_gaps():
    """Test case with gaps between numbers."""
    array = [1, 3, 4, 6, 7]
    # Expected: [(1, 1), (3, 4), (6, 7)]
    expected = [(1, 1), (3, 4), (6, 7)]
    assert summarize_ranges(array) == expected

def test_summarize_ranges_with_duplicates_if_allowed_by_input_contract():
    """
    Test case for an array that might violate the 'without duplicates' contract,
    though the logic should handle it based on the comparison logic.
    Since the input is specified as 'without duplicates', we test a case that
    might stress the logic if duplicates were present (though the logic relies on
    strict increment).
    If the input strictly follows the contract, this test focuses on the logic flow.
    """
    # Based on the logic: if num - end != 1, it closes the range.
    # If array = [1, 2, 2, 3] (violates contract):
    # start=1, end=2. num=2. 2-2 != 1. res.append((1, 2)). start=2, end=2.
    # num=3. 3-2 == 1. end=3.
    # Final: res.append((2, 3)). Result: [(1, 2), (2, 3)]
    array = [1, 2, 2, 3]
    expected = [(1, 2), (2, 3)]
    assert summarize_ranges(array) == expected