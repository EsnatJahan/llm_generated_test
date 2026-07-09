import pytest
from source_module import minimum_waiting_time

def test_minimum_waiting_time_example_one():
    """Tests the minimum waiting time calculation for the first example case."""
    queries = [3, 2, 1, 2, 6]
    expected_output = 17
    assert minimum_waiting_time(queries) == expected_output

def test_minimum_waiting_time_example_two():
    """Tests the minimum waiting time calculation for the second example case."""
    queries = [3, 2, 1]
    expected_output = 4
    assert minimum_waiting_time(queries) == expected_output

def test_minimum_waiting_time_example_three():
    """Tests the minimum waiting time calculation for the third example case."""
    queries = [1, 2, 3, 4]
    expected_output = 10
    assert minimum_waiting_time(queries) == expected_output

def test_minimum_waiting_time_example_four_equal_values():
    """Tests the minimum waiting time calculation when all query times are equal."""
    queries = [5, 5, 5, 5]
    expected_output = 30
    assert minimum_waiting_time(queries) == expected_output

def test_minimum_waiting_time_empty_list():
    """Tests the minimum waiting time calculation for an empty list of queries."""
    queries = []
    expected_output = 0
    assert minimum_waiting_time(queries) == expected_output

def test_minimum_waiting_time_single_element():
    """Tests the minimum waiting time calculation for a list with a single element."""
    queries = [10]
    # n=1, should return 0 based on the implementation (if n in (0, 1): return 0)
    expected_output = 0
    assert minimum_waiting_time(queries) == expected_output

def test_minimum_waiting_time_two_elements():
    """Tests the minimum waiting time calculation for a list with two elements."""
    queries = [5, 10]
    # Sorted: [5, 10]. n=2.
    # Calculation: 5 * (2 - 0 - 1) + 10 * (2 - 1 - 1) = 5 * 1 + 10 * 0 = 5
    expected_output = 5
    assert minimum_waiting_time(queries) == expected_output

def test_minimum_waiting_time_unsorted_input():
    """Tests if the function correctly handles unsorted input by sorting internally."""
    queries = [6, 1, 2, 3, 2]
    # Sorted: [1, 2, 2, 3, 6]. n=5
    # Calculation: 1*(4) + 2*(3) + 2*(2) + 3*(1) + 6*(0)
    # = 4 + 6 + 4 + 3 + 0 = 17
    expected_output = 17
    assert minimum_waiting_time(queries) == expected_output

def test_minimum_waiting_time_large_values():
    """Tests the function with larger integer values."""
    queries = [100, 200]
    # Sorted: [100, 200]. n=2
    # Calculation: 100 * 1 + 200 * 0 = 100
    expected_output = 100
    assert minimum_waiting_time(queries) == expected_output