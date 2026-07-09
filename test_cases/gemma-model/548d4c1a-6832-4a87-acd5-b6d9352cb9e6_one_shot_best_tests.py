from __future__ import annotations
import pytest
from source_module import geometric_series

def test_geometric_series_positive_integers():
    """Tests the geometric series calculation with positive integer inputs."""
    # geometric_series(4, 2, 2) -> [2, 4.0, 8.0, 16.0]
    expected = [2, 4.0, 8.0, 16.0]
    result = geometric_series(4, 2, 2)
    assert result == expected

def test_geometric_series_float_inputs():
    """Tests the geometric series calculation with float inputs."""
    # geometric_series(4.0, 2.0, 2.0) -> [2.0, 4.0, 8.0, 16.0]
    expected = [2.0, 4.0, 8.0, 16.0]
    result = geometric_series(4.0, 2.0, 2.0)
    assert result == expected

def test_geometric_series_float_ratio():
    """Tests the geometric series calculation with float inputs and ratio."""
    # geometric_series(4.1, 2.1, 2.1) -> [2.1, 4.41, 9.261000000000001, 19.448100000000004]
    expected = [2.1, 4.41, 9.261000000000001, 19.448100000000004]
    result = geometric_series(4.1, 2.1, 2.1)
    assert result == expected

def test_geometric_series_negative_ratio_positive_start():
    """Tests the geometric series calculation with a negative common ratio."""
    # geometric_series(4, 2, -2) -> [2, -4.0, 8.0, -16.0]
    expected = [2, -4.0, 8.0, -16.0]
    result = geometric_series(4, 2, -2)
    assert result == expected

def test_geometric_series_negative_start_negative_ratio():
    """Tests the geometric series calculation with negative start term and positive ratio."""
    # geometric_series(4, -2, 2) -> [-2, -4.0, -8.0, -16.0]
    expected = [-2, -4.0, -8.0, -16.0]
    result = geometric_series(4, -2, 2)
    assert result == expected

def test_geometric_series_negative_nth_term():
    """Tests the case where nth_term is negative, expecting an empty list."""
    # geometric_series(-4, 2, 2) -> []
    expected = []
    result = geometric_series(-4, 2, 2)
    assert result == expected

def test_geometric_series_zero_nth_term():
    """Tests the case where nth_term is zero, expecting an empty list."""
    # geometric_series(0, 100, 500) -> []
    expected = []
    result = geometric_series(0, 100, 500)
    assert result == expected

def test_geometric_series_zero_start_term_and_ratio():
    """Tests the case where start_term_a and common_ratio_r are zero."""
    # geometric_series(0, 0, 0) -> []
    expected = []
    result = geometric_series(0, 0, 0)
    assert result == expected

def test_geometric_series_nth_term_one():
    """Tests the case where nth_term is 1, expecting a single element list."""
    # geometric_series(1, 1, 1) -> [1]
    expected = [1]
    result = geometric_series(1, 1, 1)
    assert result == expected

def test_geometric_series_zero_start_term_non_zero_ratio():
    """Tests the case where start_term_a is zero but ratio is non-zero."""
    # Based on logic: if start_term_a is 0