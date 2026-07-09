import matplotlib.pyplot
import pytest
from source_module import digital_differential_analyzer_line

def test_diagonal_line_positive_slope():
    """
    Tests the DDA algorithm for a diagonal line with positive slope,
    matching the doctest example.
    """
    p1 = (1, 1)
    p2 = (4, 4)
    expected = [(2, 2), (3, 3), (4, 4)]
    result = digital_differential_analyzer_line(p1, p2)
    assert result == expected

def test_horizontal_line():
    """
    Tests the DDA algorithm for a horizontal line (y1 == y2).
    """
    p1 = (1, 5)
    p2 = (5, 5)
    # dx = 4, dy = 0, steps = 4. x_increment = 1.0, y_increment = 0.0
    # Points should be (2, 5), (3, 5), (4, 5), (5, 5)
    expected = [(2, 5), (3, 5), (4, 5), (5, 5)]
    result = digital_differential_analyzer_line(p1, p2)
    assert result == expected

def test_vertical_line():
    """
    Tests the DDA algorithm for a vertical line (x1 == x2).
    """
    p1 = (3, 1)
    p2 = (3, 5)
    # dx = 0, dy = 4, steps = 4. x_increment = 0.0, y_increment = 1.0
    # Points should be (3, 2), (3, 3), (3, 4), (3, 5)
    expected = [(3, 2), (3, 3), (3, 4), (3, 5)]
    result = digital_differential_analyzer_line(p1, p2)
    assert result == expected

def test_line_with_negative_slope():
    """
    Tests the DDA algorithm for a line with a negative slope.
    """
    p1 = (10, 10)
    p2 = (4, 4)
    # dx = -6, dy = -6, steps = 6. x_increment = -1.0, y_increment = -1.0
    # Points should be (9, 9), (8, 8), (7, 7), (6, 6), (5, 5), (4, 4)
    expected = [(9, 9), (8, 8), (7, 7), (6, 6), (5, 5), (4, 4)]
    result = digital_differential_analyzer_line(p1, p2)
    assert result == expected

def test_line_with_mixed_direction():
    """
    Tests the DDA algorithm for a line where dx and dy have different signs.
    """
    p1 = (0, 10)
    p2 = (5, 0)
    # dx = 5, dy = -10, steps = 10. x_increment = 0.5, y_increment = -1.0
    # Iterations:
    # 0: (0.5, 9) -> (1, 9)
    # 1: (1.0, 8) -> (1, 8)
    # ...
    # 5: (2.5, 5) -> (3, 5)
    # 6: (3.0, 4) -> (3, 4)
    # ...
    # 10: (5.0, 0) -> (5, 0)
    
    # Tracing the rounding:
    # Initial: x=0.0, y=10.0
    # Step 1: x=0.5, y=9.0 -> (1, 9)
    # Step 2: x=1.0, y=8.0 -> (1, 8)
    # Step 3: x=1.5, y=7.0 -> (2, 7)
    # Step 4: x=2.0, y=6.0 -> (2, 6)
    # Step 5: x=2.5, y