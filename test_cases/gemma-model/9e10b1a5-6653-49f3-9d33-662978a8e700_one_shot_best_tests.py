import matplotlib.pyplot
import pytest
from source_module import digital_differential_analyzer_line

def test_digital_differential_analyzer_line_diagonal_simple():
    """Tests the DDA algorithm for a simple diagonal line (1,1) to (4,4)."""
    p1 = (1, 1)
    p2 = (4, 4)
    expected = [(2, 2), (3, 3), (4, 4)]
    result = digital_differential_analyzer_line(p1, p2)
    assert result == expected

def test_digital_differential_analyzer_line_horizontal():
    """Tests the DDA algorithm for a purely horizontal line."""
    p1 = (1, 5)
    p2 = (5, 5)
    # dx=4, dy=0, steps=4. x_inc=1.0, y_inc=0.0
    # Iterations: (2, 5), (3, 5), (4, 5), (5, 5)
    expected = [(2, 5), (3, 5), (4, 5), (5, 5)]
    result = digital_differential_analyzer_line(p1, p2)
    assert result == expected

def test_digital_differential_analyzer_line_vertical():
    """Tests the DDA algorithm for a purely vertical line."""
    p1 = (3, 1)
    p2 = (3, 5)
    # dx=0, dy=4, steps=4. x_inc=0.0, y_inc=1.0
    # Iterations: (3, 2), (3, 3), (3, 4), (3, 5)
    expected = [(3, 2), (3, 3), (3, 4), (3, 5)]
    result = digital_differential_analyzer_line(p1, p2)
    assert result == expected

def test_digital_differential_analyzer_line_negative_slope():
    """Tests the DDA algorithm for a line with negative slope."""
    p1 = (10, 10)
    p2 = (4, 5)
    # dx = 4 - 10 = -6
    # dy = 5 - 10 = -5
    # steps = max(6, 5) = 6
    # x_increment = -6 / 6.0 = -1.0
    # y_increment = -5 / 6.0 = -0.8333...
    # Start: (10, 10)
    # 1: x=9, y=9.166 -> (9, 9)
    # 2: x=8, y=8.333 -> (8, 8)
    # 3: x=7, y=7.5 -> (7, 8)
    # 4: x=6, y=6.666 -> (6, 7)
    # 5: x=5, y=5.833 -> (5, 6)
    # 6: x=4, y=5.0 -> (4, 5)
    expected = [(9, 9), (8, 8), (7, 8), (6, 7), (5, 6), (4, 5)]
    result = digital_differential_analyzer_line(p1, p2)
    assert result == expected

def test_digital_differential_analyzer_line_zero_distance():
    """Tests the case where the start and end points are the same."""
    p1 = (5, 5)
    p2 = (5, 5)
    # dx=0, dy=0, steps=0. The loop range(0) will not execute.
    expected = []
    result = digital_differential_analyzer_line(p1, p2)
    assert result == expected

def test_digital_differential_analyzer_line_single_step():
    """Tests a case requiring only one step (e.g., dx=1, dy=0)."""
    p1 = (1, 1)
    p2 = (2, 1)
    # dx=1, dy=0, steps=1. x_inc=1.0, y_inc=0.0
    # Iteration 1: x=2.0, y=

# --- New tests from Iteration 2 ---
import matplotlib.pyplot
import pytest
from unittest.mock import patch
from source_module import digital_differential_analyzer_line

def test_digital_differential_analyzer_line_diagonal_simple():
    """
    Test the documented diagonal case: (1, 1) to (4, 4).
    This verifies the core functionality based on the provided doctest.
    """
    p1 = (1, 1)
    p2 = (4, 4)
    expected = [(2, 2), (3, 3), (4, 4)]
    assert digital_differential_analyzer_line(p1, p2) == expected

def test_digital_differential_analyzer_line_horizontal():
    """
    Test a horizontal line case. dx=0, dy=k. Steps should be abs(dy).
    p1=(1, 2), p2=(5, 2). Steps=4. x_inc=0, y_inc=0.5.
    The loop runs 4 times. x stays 1 (rounded), y goes 2.5, 3.0, 3.5, 4.0, 4.5, 5.0.
    Rounding should handle the float arithmetic.
    """
    p1 = (1, 2)
    p2 = (5, 2)
    # dx=4, dy=0. steps=4. x_inc=1.0, y_inc=0.0
    # Iter 1: x=2.0, y=2.0 -> (2, 2)
    # Iter 2: x=3.0, y=2.0 -> (3, 2)
    # Iter 3: x=4.0, y=2.0 -> (4, 2)
    # Iter 4: x=5.0, y=2.0 -> (5, 2)
    expected = [(2, 2), (3, 2), (4, 2), (5, 2)]
    assert digital_differential_analyzer_line(p1, p2) == expected

def test_digital_differential_analyzer_line_vertical():
    """
    Test a vertical line case. dx=0, dy=k. Steps should be abs(dy).
    p1=(3, 1), p2=(3, 5). Steps=4. x_inc=0.0, y_inc=1.0.
    """
    p1 = (3, 1)
    p2 = (3, 5)
    # dx=0, dy=4. steps=4. x_inc=0.0, y_inc=1.0
    # Iter 1: x=3.0, y=2.0 -> (3, 2)
    # Iter 2: x=3.0, y=3.0 -> (3, 3)
    # Iter 3: x=3.0, y=4.0 -> (3, 4)
    # Iter 4: x=3.0, y=5.0 -> (3, 5)
    expected = [(3, 2), (3, 3), (3, 4), (3, 5)]
    assert digital_differential_analyzer_line(p1, p2) == expected

def test_digital_differential_analyzer_line_negative_slope():
    """
    Test a line with negative slope. p1=(1, 5), p2=(4, 1).
    dx=3, dy=-4. steps=4. x_inc=0.75, y_inc=-1.0.
    """
    p1 = (1, 5)
    p2 = (4, 1)
    # dx=3, dy=-4. steps=4. x_inc=0.75, y_inc=-1.0
    # Start: x=1.0, y=5.0
    # Iter 1: x=1.75, y=4.0 -> (2, 4)
    # Iter 2: x=2.5, y=3.0 -> (3, 3)
    # Iter 3: x=3.25, y=2.0 -> (3, 2)
    # Iter 4: x=4.0, y=1.0 -> (4, 1)