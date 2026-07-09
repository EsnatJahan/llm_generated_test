import pytest
from source_module import average_absolute_deviation

def test_average_absolute_deviation_single_element():
    """Test case for a list containing a single element, expected result is 0.0."""
    assert average_absolute_deviation([0]) == 0.0

def test_average_absolute_deviation_simple_case():
    """Test case for a simple list [4, 1, 3, 2], expected result is 1.0."""
    # Average = (4+1+3+2)/4 = 10/4 = 2.5
    # Deviation = |4-2.5| + |1-2.5| + |3-2.5| + |2-2.5|
    # Deviation = 1.5 + 1.5 + 0.5 + 0.5 = 4.0
    # Average Absolute Deviation = 4.0 / 4 = 1.0
    assert average_absolute_deviation([4, 1, 3, 2]) == 1.0

def test_average_absolute_deviation_larger_set():
    """Test case for a larger set [2, 70, 6, 50, 20, 8, 4, 0], expected result is 20.0."""
    # Sum = 2 + 70 + 6 + 50 + 20 + 8 + 4 + 0 = 160
    # Average = 160 / 8 = 20.0
    # Deviations: |2-20| + |70-20| + |6-20| + |50-20| + |20-20| + |8-20| + |4-20| + |0-20|
    # Deviations: 18 + 50 + 14 + 30 + 0 + 12 + 16 + 20 = 160
    # Average Absolute Deviation = 160 / 8 = 20.0
    assert average_absolute_deviation([2, 70, 6, 50, 20, 8, 4, 0]) == 20.0

def test_average_absolute_deviation_negative_and_positive():
    """Test case involving negative numbers [-20, 0, 30, 15], expected result is 16.25."""
    # Sum = -20 + 0 + 30 + 15 = 25
    # Average = 25 / 4 = 6.25
    # Deviations: |-20 - 6.25| + |0 - 6.25| + |30 - 6.25| + |15 - 6.25|
    # Deviations: |-26.25| + |-6.25| + |23.75| + |8.75|
    # Deviations: 26.25 + 6.25 + 23.75 + 8.75 = 65.0
    # Average Absolute Deviation = 65.0 / 4 = 16.25
    assert average_absolute_deviation([-20, 0, 30, 15]) == 16.25

def test_average_absolute_deviation_empty_list_raises_value_error():
    """Test that an empty list raises a ValueError as specified in the docstring."""
    with pytest.raises(ValueError, match="List is empty"):
        average_absolute_deviation([])