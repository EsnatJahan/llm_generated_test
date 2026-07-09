import pytest
from source_module import minimum_waiting_time

def test_minimum_waiting_time_empty_list():
    """Test case for an empty list of queries, expecting 0 waiting time."""
    queries = []
    expected_output = 0
    assert minimum_waiting_time(queries) == expected_output

def test_minimum_waiting_time_single_element():
    """Test case for a list with a single element, expecting 0 waiting time based on implementation."""
    # The implementation handles n=1 case by returning 0
    queries = [10]
    expected_output = 0
    assert minimum_waiting_time(queries) == expected_output

def test_minimum_waiting_time_two_elements():
    """Test case for a list with two elements, expecting 0 waiting time based on implementation."""
    # The implementation handles n=2 case by returning 0
    queries = [5, 10]
    expected_output = 0
    assert minimum_waiting_time(queries) == expected_output

def test_minimum_waiting_time_example_1():
    """Test case based on the first doctest example: [3, 2, 1, 2, 6] -> 17."""
    queries = [3, 2, 1, 2, 6]
    expected_output = 17
    assert minimum_waiting_time(queries) == expected_output

def test_minimum_waiting_time_example_2():
    """Test case based on the second doctest example: [3, 2, 1] -> 4."""
    queries = [3, 2, 1]
    expected_output = 4
    assert minimum_waiting_time(queries) == expected_output

def test_minimum_waiting_time_example_3():
    """Test case based on the third doctest example: [1, 2, 3, 4] -> 10."""
    queries = [1, 2, 3, 4]
    expected_output = 10
    assert minimum_waiting_time(queries) == expected_output

def test_minimum_waiting_time_example_4_uniform():
    """Test case based on the fourth doctest example: [5, 5, 5, 5] -> 30."""
    queries = [5, 5, 5, 5]
    expected_output = 30
    assert minimum_waiting_time(queries) == expected_output

def test_minimum_waiting_time_larger_set():
    """Test case with a larger, unsorted set of queries."""
    # Sorted: [1, 2, 3, 10]
    # n = 4
    # Waiting time = 1*(4-1-1) + 2*(4-2-1) + 3*(4-3-1) + 10*(4-4-1)
    # = 1*2 + 2*1 + 3*0 + 10*(-1) -> Wait, the formula is sum(query * (n - i - 1) for i, query in enumerate(sorted(queries)))
    # i=0, query=1: 1 * (4 - 0 - 1) = 3
    # i=1, query=2: 2 * (4 - 1 - 1) = 4
    # i=2, query=3: 3 * (4 - 2 - 1) = 3
    # i=3, query=10: 10 * (4 - 3 - 1) = 0
    # Total = 3 + 4 + 3 + 0 = 10
    queries = [10, 1, 3, 2]
    expected_output = 10
    assert minimum_waiting_time(queries) == expected_output

def test_minimum_waiting_time_negative_values_if_allowed():
    """Test case with negative query times (assuming the logic holds for integers)."""
    # Sorted: [-5, -2, 1]
    # n = 3
    # i=0, query=-5: -5 * (3 - 0 - 1) = -5 * 2 = -10
    # i=1, query=-2: -2 * (3 - 1 - 1) = -2 * 1 = -2
    # i

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import minimum_waiting_time

def test_minimum_waiting_time_example_1_doc_truth():
    """
    Test case derived from doctest: minimum_waiting_time([3, 2, 1, 2, 6]) should be 17.
    This checks the core logic with a mixed list.
    """
    queries = [3, 2, 1, 2, 6]
    # Sorted queries: [1, 2, 2, 3, 6] (n=5)
    # Calculation: 1*(5-1-1) + 2*(5-2-1) + 2*(5-3-1) + 3*(5-4-1) + 6*(5-5-1)
    # = 1*3 + 2*2 + 2*1 + 3*0 + 6*(-1) -- Wait, the formula in code is: sum(query * (n - i - 1) for i, query in enumerate(sorted(queries)))
    # i=0, query=1: 1 * (5 - 0 - 1) = 1 * 4 = 4
    # i=1, query=2: 2 * (5 - 1 - 1) = 2 * 3 = 6
    # i=2, query=2: 2 * (5 - 2 - 1) = 2 * 2 = 4
    # i=3, query=3: 3 * (5 - 3 - 1) = 3 * 1 = 3
    # i=4, query=6: 6 * (5 - 4 - 1) = 6 * 0 = 0
    # Total: 4 + 6 + 4 + 3 + 0 = 17.
    expected = 17
    assert minimum_waiting_time(queries) == expected

def test_minimum_waiting_time_example_2_doc_truth():
    """
    Test case derived from doctest: minimum_waiting_time([3, 2, 1]) should be 4.
    This checks a smaller list.
    """
    queries = [3, 2, 1]
    # Sorted queries: [1, 2, 3] (n=3)
    # i=0, query=1: 1 * (3 - 0 - 1) = 1 * 2 = 2
    # i=1, query=2: 2 * (3 - 1 - 1) = 2 * 1 = 2
    # i=2, query=3: 3 * (3 - 2 - 1) = 3 * 0 = 0
    # Total: 2 + 2 + 0 = 4.
    expected = 4
    assert minimum_waiting_time(queries) == expected

def test_minimum_waiting_time_example_3_doc_truth():
    """
    Test case derived from doctest: minimum_waiting_time([1, 2, 3, 4]) should be 10.
    This checks a list with sequential increasing values.
    """
    queries = [1, 2, 3, 4]
    # Sorted queries: [1, 2, 3, 4] (n=4)
    # i=0, query=1: 1 * (4 - 0 - 1) = 1 * 3 = 3
    # i=1, query=2: 2 * (4 - 1 - 1) = 2 * 2 = 4
    # i=2, query=3: 3 * (4 - 2 - 1) = 3 * 1 = 3
    # i=3, query=4: 4 * (4 - 3 - 1) = 4 * 0 = 0
    # Total: 3 + 4 + 3 + 0 = 10.
    expected = 10
    assert minimum_waiting_time(queries) == expected