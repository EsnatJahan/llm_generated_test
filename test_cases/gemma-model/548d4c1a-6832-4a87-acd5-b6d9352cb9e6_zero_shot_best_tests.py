from __future__ import annotations
import pytest
from source_module import geometric_series

def test_geometric_series_positive_integers():
    """Tests the case where nth_term, start_term_a, and common_ratio_r are positive integers."""
    expected = [2, 4.0, 8.0, 16.0]
    result = geometric_series(4, 2, 2)
    assert result == expected

def test_geometric_series_positive_floats():
    """Tests the case where inputs are positive floats, matching doctest."""
    expected = [2.0, 4.0, 8.0, 16.0]
    result = geometric_series(4.0, 2.0, 2.0)
    assert result == expected

def test_geometric_series_float_inputs_with_precision():
    """Tests the case involving floating-point inputs to check precision matching doctest."""
    expected = [2.1, 4.41, 9.261000000000001, 19.448100000000004]
    result = geometric_series(4.1, 2.1, 2.1)
    assert result == expected

def test_geometric_series_negative_ratio_positive_start():
    """Tests the case with a negative common ratio and positive start term."""
    expected = [2, -4.0, 8.0, -16.0]
    result = geometric_series(4, 2, -2)
    assert result == expected

def test_geometric_series_negative_start_negative_ratio():
    """Tests the case with a negative start term and a positive common ratio."""
    expected = [-2, -4.0, -8.0, -16.0]
    result = geometric_series(4, -2, 2)
    assert result == expected

def test_geometric_series_negative_nth_term():
    """Tests the case where nth_term is negative, expecting an empty list based on doctest."""
    expected = []
    result = geometric_series(-4, 2, 2)
    assert result == expected

def test_geometric_series_zero_nth_term():
    """Tests the case where nth_term is zero, expecting an empty list based on doctest."""
    expected = []
    result = geometric_series(0, 100, 500)
    assert result == expected

def test_geometric_series_zero_start_term():
    """Tests the case where the start term is zero, expecting an empty list based on doctest."""
    expected = []
    result = geometric_series(4, 0, 2)
    assert result == expected

def test_geometric_series_zero_start_and_ratio():
    """Tests the case where both start term and ratio are zero, expecting an empty list based on doctest."""
    expected = []
    result = geometric_series(4, 0, 0)
    assert result == expected

def test_geometric_series_single_term():
    """Tests the case where nth_term is 1, expecting only the start term."""
    expected = [1]
    result = geometric_series(1, 1, 1)
    assert result == expected

def test_geometric_series_zero_inputs_edge_case():
    """Tests the specific edge case geometric_series(0, 0, 0) returning an empty list."""
    expected = []
    result = geometric_series(0, 0, 0)
    assert result == expected

def test_geometric_series_invalid_input_missing_arg():
    """Tests that providing fewer than three arguments returns an empty list due to the initial check."""
    # The check is: if not all((nth_term, start_term_a, common_ratio_r)): return []
    result_missing_arg = geometric_series(4, 2)
    assert result_missing_arg == []

def test_geometric_series_invalid_input_none_value():
    """Tests that providing None for any argument returns an empty list."""
    result_none_nth = geometric_series(None, 2, 2)
    assert result_none_nth == []
    result_none_start = geometric_series(4, None, 2)
    assert result_none_start == []

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import geometric_series

def test_geometric_series_doctests_verification():
    """
    Verifies all provided doctests to ensure the core logic matches expected outputs.
    This serves as a comprehensive check against known correct values.
    """
    # Test case 1: Positive integers
    assert geometric_series(4, 2, 2) == [2, 4.0, 8.0, 16.0]

    # Test case 2: Positive floats
    assert geometric_series(4.0, 2.0, 2.0) == [2.0, 4.0, 8.0, 16.0]

    # Test case 3: Floats with precision issues
    expected_3 = [2.1, 4.41, 9.261000000000001, 19.448100000000004]
    assert geometric_series(4.1, 2.1, 2.1) == expected_3

    # Test case 4: Negative ratio
    assert geometric_series(4, 2, -2) == [2, -4.0, 8.0, -16.0]

    # Test case 5: Negative start term, positive ratio
    assert geometric_series(4, -2, 2) == [-2, -4.0, -8.0, -16.0]

    # Test case 6: Negative nth_term (should return empty list based on doctest)
    assert geometric_series(-4, 2, 2) == []

    # Test case 7: Zero nth_term
    assert geometric_series(0, 100, 500) == []

    # Test case 8: nth_term = 1
    assert geometric_series(1, 1, 1) == [1]

    # Test case 9: Zero inputs
    assert geometric_series(0, 0, 0) == []

def test_geometric_series_edge_case_zero_ratio():
    """
    FIX: Test the case where the common ratio is zero.
    If r=0, the series should be [a, 0, 0, ...] if nth_term > 1, or just [a] if nth_term=1.
    The current implementation logic needs verification here.
    If r=0, multiple becomes 0 after the first term.
    """
    # nth_term=3, a=5, r=0. Expected: [5, 0, 0]
    assert geometric_series(3, 5, 0.0) == [5.0, 0.0, 0.0]

def test_geometric_series_edge_case_ratio_one():
    """
    FIX: Test the case where the common ratio is 1.
    If r=1, the series should be [a, a, a, ...].
    """
    # nth_term=4, a=3, r=1. Expected: [3, 3, 3, 3]
    assert geometric_series(4, 3, 1.0) == [3.0, 3.0, 3.0, 3.0]

def test_geometric_series_edge_case_ratio_negative_one():
    """
    FIX: Test the case where the common ratio is -1.
    If r=-1, the series should alternate: [a, -a, a, -a, ...].
    """
    # nth_term=5, a=10, r=-1. Expected: [10, -10, 10, -10, 10]
    assert geometric_series(5, 10, -1.0) == [10.0, -10.0, 10.0, -10.0, 10.0]

def test_geometric_series_edge_case_start_term_zero():
    """
    FIX: Test the case where the starting term is zero.
    If a=0, all subsequent terms must be zero, regardless of r.
    """
    # nth_term=4, a=0, r=5. Expected: [0, 0, 0, 0]
    assert geometric_