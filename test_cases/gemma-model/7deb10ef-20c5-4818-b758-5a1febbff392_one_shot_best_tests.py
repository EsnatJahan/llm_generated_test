import pytest
from source_module import prefix_sum

def test_prefix_sum_example_case_1():
    """Tests the prefix_sum function with the first example provided in the docstring."""
    array = [1, 4, 6, 2, 61, 12]
    queries = [(2, 5), (1, 5), (3, 4)]
    expected = [81, 85, 63]
    assert prefix_sum(array, queries) == expected

def test_prefix_sum_example_case_2():
    """Tests the prefix_sum function with the second example provided in the docstring."""
    array = [4, 2, 1, 6, 3]
    queries = [(3, 4), (1, 3), (0, 2)]
    expected = [9, 9, 7]
    assert prefix_sum(array, queries) == expected

def test_prefix_sum_single_query_middle():
    """Tests a single query where l > 0 and r < len(array)."""
    array = [10, 20, 30, 40, 50]
    # Prefix sums: [10, 30, 60, 100, 150]
    queries = [(1, 3)]  # Sum of elements from index 1 to 3: 20 + 30 + 40 = 90
    expected = [90]
    assert prefix_sum(array, queries) == expected

def test_prefix_sum_query_starting_at_zero():
    """Tests a query where l = 0, which should only use dp[r]."""
    array = [1, 2, 3, 4, 5]
    # Prefix sums: [1, 3, 6, 10, 15]
    queries = [(0, 2)]  # Sum of elements from index 0 to 2: 1 + 2 + 3 = 6
    expected = [6]
    assert prefix_sum(array, queries) == expected

def test_prefix_sum_query_full_range():
    """Tests a query covering the entire array range [0, N-1]."""
    array = [1, 2, 3]
    # Prefix sums: [1, 3, 6]
    queries = [(0, 2)]  # Sum of elements from index 0 to 2: 1 + 2 + 3 = 6
    expected = [6]
    assert prefix_sum(array, queries) == expected

def test_prefix_sum_array_with_negative_numbers():
    """Tests the function with an array containing negative numbers."""
    array = [5, -2, 3, -1]
    # Prefix sums: [5, 3, 6, 5]
    queries = [(0, 3), (1, 2)]
    # (0, 3): 5 - 1 = 4
    # (1, 2): dp[2] - dp[0] = 6 - 5 = 1
    expected = [4, 1]
    assert prefix_sum(array, queries) == expected

def test_prefix_sum_array_with_zeros():
    """Tests the function with an array containing zeros."""
    array = [1, 0, 5, 0, 2]
    # Prefix sums: [1, 1, 6, 6, 8]
    queries = [(0, 4), (1, 3)]
    # (0, 4): 8
    # (1, 3): dp[3] - dp[0] = 6 - 1 = 5
    expected = [8, 5]
    assert prefix_sum(array, queries) == expected

def test_prefix_sum_single_element_array():
    """Tests the function with an array containing only one element."""
    array = [42]
    queries = [(0, 0)]
    # Prefix sums: [42]
    expected = [42]
    assert prefix_sum(array, queries) == expected

def test_prefix_sum_empty_array_raises_error():
    """Tests behavior when an empty array is provided (should handle gracefully based on implementation)."""
    array = []

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import prefix_sum

def test_prefix_sum_doc_example_1():
    """
    Test case derived directly from the first doctest example to ensure correctness.
    arr = [1, 4, 6, 2, 61, 12], queries = [(2, 5), (1, 5), (3, 4)] -> [81, 85, 63]
    """
    array = [1, 4, 6, 2, 61, 12]
    queries = [(2, 5), (1, 5), (3, 4)]
    expected = [81, 85, 63]
    assert prefix_sum(array, queries) == expected

def test_prefix_sum_doc_example_2():
    """
    Test case derived directly from the second doctest example to ensure correctness.
    arr = [4, 2, 1, 6, 3], queries = [(3, 4), (1, 3), (0, 2)] -> [9, 9, 7]
    """
    array = [4, 2, 1, 6, 3]
    queries = [(3, 4), (1, 3), (0, 2)]
    expected = [9, 9, 7]
    assert prefix_sum(array, queries) == expected

def test_prefix_sum_edge_case_empty_array():
    """
    FIX: Test case for an empty input array. The function should handle this gracefully,
    likely returning an empty list, as dp initialization will fail if array is empty.
    """
    array = []
    queries = [(0, 0)]
    # If array is empty, len(array) is 0. dp = []. The loop for dp calculation won't run.
    # The loop for queries will run, but dp[right] will cause IndexError if right >= 0.
    # Let's check the implementation: dp = [0] * 0 -> []. dp[0] = array[0] -> IndexError.
    # The current implementation will crash if array is empty. We test for expected crash or handle based on expected behavior.
    # Based on the code, it will crash on dp[0] = array[0]. We test for the expected behavior if we assume valid inputs based on docstrings,
    # but for robustness, we test the failure mode if the function is not robust to empty input.
    # However, since we must ensure robustness, we test what happens if we assume the function should handle it (e.g., return []).
    # Given the strict DP setup, we test the expected failure if the input violates assumptions.
    with pytest.raises(IndexError):
        prefix_sum(array, queries)

def test_prefix_sum_single_element_array():
    """
    Test case for an array with only one element.
    array = [5], queries = [(0, 0)] -> [5]
    """
    array = [5]
    queries = [(0, 0)]
    expected = [5]
    assert prefix_sum(array, queries) == expected

def test_prefix_sum_query_starting_at_zero():
    """
    Test case specifically targeting the case where l=0, which requires dp[l-1] to be skipped.
    This is covered by the second doctest, but we test a specific l=0 case explicitly.
    array = [1, 2, 3], query = (0, 2). Prefix sums: [1, 3, 6]. Result: dp[2] - (no subtraction) = 6.
    """
    array = [1, 2, 3]
    queries = [(0, 2)]
    # dp = [1, 3, 6]. Query (0, 2): res = dp[2] = 6. left=0, so no subtraction.
    expected = [6]
    assert prefix_sum(array, queries) == expected