import pytest
from source_module import prefix_sum

def test_prefix_sum_example_one():
    """
    Tests the prefix_sum function with the first example provided in the docstring.
    """
    array = [1, 4, 6, 2, 61, 12]
    queries = [(2, 5), (1, 5), (3, 4)]
    expected_output = [81, 85, 63]
    assert prefix_sum(array, queries) == expected_output

def test_prefix_sum_example_two():
    """
    Tests the prefix_sum function with the second example provided in the docstring.
    """
    array = [4, 2, 1, 6, 3]
    queries = [(3, 4), (1, 3), (0, 2)]
    expected_output = [9, 9, 7]
    assert prefix_sum(array, queries) == expected_output

def test_prefix_sum_single_query_middle():
    """
    Tests a case with a single query in the middle of the array.
    Array: [1, 2, 3, 4, 5, 6]
    Prefix sums: [1, 3, 6, 10, 15, 21]
    Query (2, 4): Sum of elements at indices 2, 3, 4 (3 + 4 + 5 = 12)
    Using formula: dp[4] - dp[2-1] = dp[4] - dp[1] = 15 - 3 = 12
    """
    array = [1, 2, 3, 4, 5, 6]
    queries = [(2, 4)]
    expected_output = [12]
    assert prefix_sum(array, queries) == expected_output

def test_prefix_sum_query_starting_at_zero():
    """
    Tests a query where the left index (l) is 0, which should not subtract a previous prefix sum.
    Array: [4, 2, 1, 6, 3]
    Prefix sums: [4, 6, 7, 13, 16]
    Query (0, 2): Sum of elements at indices 0, 1, 2 (4 + 2 + 1 = 7)
    Using formula: dp[2] (7) since left=0.
    """
    array = [4, 2, 1, 6, 3]
    queries = [(0, 2)]
    expected_output = [7]
    assert prefix_sum(array, queries) == expected_output

def test_prefix_sum_query_spanning_entire_array():
    """
    Tests a query that spans the entire array (l=0, r=N-1).
    Array: [10, 20, 30]
    Prefix sums: [10, 30, 60]
    Query (0, 2): Sum = 60
    Using formula: dp[2] (60) since left=0.
    """
    array = [10, 20, 30]
    queries = [(0, 2)]
    expected_output = [60]
    assert prefix_sum(array, queries) == expected_output

def test_prefix_sum_query_single_element():
    """
    Tests a query for a single element.
    Array: [10, 20, 30]
    Prefix sums: [10, 30, 60]
    Query (1, 1): Element at index 1 (20)
    Using formula: dp[1] - dp[1-1] = dp[1] - dp[0] = 30 - 10 = 20
    """
    array = [10, 20, 30]
    queries = [(1, 1)]
    expected_output = [20]
    assert prefix_sum(array, queries) == expected_output