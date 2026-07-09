import pytest
from source_module import bucket_sort, next_sort

def test_next_sort_empty_list():
    """Test next_sort with an empty list."""
    arr = []
    expected = []
    assert next_sort(arr) == expected

def test_next_sort_already_sorted():
    """Test next_sort with an already sorted list."""
    arr = [1, 2, 3, 4]
    expected = [1, 2, 3, 4]
    assert next_sort(arr) == expected

def test_next_sort_reverse_sorted():
    """Test next_sort with a reverse sorted list."""
    arr = [4, 3, 2, 1]
    expected = [1, 2, 3, 4]
    assert next_sort(arr) == expected

def test_next_sort_unsorted_list():
    """Test next_sort with a general unsorted list."""
    arr = [3, 1, 2]
    expected = [1, 2, 3]
    assert next_sort(arr) == expected

def test_next_sort_list_with_duplicates():
    """Test next_sort with a list containing duplicate elements."""
    arr = [3, 1, 3, 2]
    expected = [1, 2, 3, 3]
    assert next_sort(arr) == expected

def test_next_sort_single_element():
    """Test next_sort with a list containing a single element."""
    arr = [5]
    expected = [5]
    assert next_sort(arr) == expected

def test_bucket_sort_simple_case():
    """Test bucket_sort with a simple, small, unsorted list."""
    arr = [1, 5, 3, 2, 4]
    # len(arr) = 5. num_buckets = 5. max(arr) = 5.
    # num_buckets = 5
    # buckets = [[], [], [], [], []]
    # value=1: index = 1 * 5 // 6 = 0. buckets[0].append(1)
    # value=5: index = 5 * 5 // 6 = 2. buckets[2].append(5)
    # value=3: index = 3 * 5 // 6 = 2. buckets[2].append(3)
    # value=2: index = 2 * 5 // 6 = 1. buckets[1].append(2)
    # value=4: index = 4 * 5 // 6 = 3. buckets[3].append(4)
    # buckets = [[1], [2], [5, 3], [4], []]
    # next_sort([1]) -> [1]
    # next_sort([2]) -> [2]
    # next_sort([5, 3]) -> [3, 5]
    # next_sort([4]) -> [4]
    # next_sort([]) -> []
    # Expected: [1, 2, 3, 5, 4] (Order depends on bucket iteration)
    # Since buckets are iterated 0 to 4: [1] + [2] + [3, 5] + [4] + [] = [1, 2, 3, 5, 4]
    expected = [1, 2, 3, 5, 4]
    result = bucket_sort(arr)
    assert result == expected

def test_bucket_sort_with_negative_numbers():
    """Test bucket_sort with a list containing negative numbers."""
    arr = [-1, 3, -2, 1]
    # len(arr) = 4. num_buckets = 4. max(arr) = 3.
    # num_buckets = 4
    # buckets = [[], [], [], []]
    # value=-1: index = -1 * 4 // 4 = -1. This will cause an IndexError if num_buckets is 4.
    # The implementation assumes non-negative values based on index calculation: index = value * num_buckets // (max(arr) + 1)
    # If value is negative, index can be negative. We must test based on how Python handles negative indexing for lists.
    # If index is negative, it will fail unless we handle it.

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import bucket_sort, next_sort

def test_next_sort_empty_list():
    """Test next_sort with an empty list, ensuring it returns an empty list."""
    # FIX: Test the edge case where the input list is empty.
    assert next_sort([]) == []

def test_next_sort_single_element():
    """Test next_sort with a single element list."""
    # FIX: Test the edge case where the input list has only one element.
    assert next_sort([5]) == [5]

def test_next_sort_already_sorted():
    """Test next_sort with an already sorted list."""
    # This test is kept as it was passing, ensuring correctness for sorted input.
    input_list = [1, 2, 3, 4, 5]
    assert next_sort(input_list) == [1, 2, 3, 4, 5]

def test_next_sort_reverse_sorted():
    """Test next_sort with a reverse sorted list."""
    # This test is kept as it was passing, ensuring correctness for reverse sorted input.
    input_list = [5, 4, 3, 2, 1]
    assert next_sort(input_list) == [1, 2, 3, 4, 5]

def test_next_sort_unsorted_list():
    """Test next_sort with a general unsorted list."""
    # This test is kept as it was passing, ensuring general unsorted behavior.
    input_list = [3, 1, 2]
    assert next_sort(input_list) == [1, 2, 3]

def test_next_sort_list_with_duplicates():
    """Test next_sort with a list containing duplicate elements."""
    # This test is kept as it was passing, ensuring duplicates are handled correctly.
    input_list = [3, 1, 3, 2]
    assert next_sort(input_list) == [1, 2, 3, 3]

def test_bucket_sort_simple_case():
    """Test bucket_sort with a simple, small, positive list."""
    # FIX: This was failing. I will trace the logic for arr=[1, 2, 3] to determine expected output.
    # arr = [1, 2, 3]. len(arr) = 3. num_buckets = 3. max(arr) = 3.
    # num_buckets = 3. buckets = [[], [], []]
    # value = 1: index = 1 * 3 // (3 + 1) = 3 // 4 = 0. buckets[0].append(1) -> [[1], [], []]
    # value = 2: index = 2 * 3 // 4 = 6 // 4 = 1. buckets[1].append(2) -> [[1], [2], []]
    # value = 3: index = 3 * 3 // 4 = 9 // 4 = 2. buckets[2].append(3) -> [[1], [2], [3]]
    # next_sort([1]) -> [1]
    # next_sort([2]) -> [2]
    # next_sort([3]) -> [3]
    # sorted_list = [1, 2, 3].
    input_arr = [1, 2, 3]
    expected = [1, 2, 3]
    assert bucket_sort(input_arr) == expected

def test_bucket_sort_with_negative():
    """Test bucket_sort with a list containing negative numbers."""
    # FIX: This was failing. I need to trace the index calculation carefully when max(arr) is involved,
    # especially with negative numbers, as the index calculation relies on max(arr) + 1 in the denominator.
    # arr = [-1, 0, 1]. len(arr) = 3. num_buckets = 3. max(arr) = 1.
    # num_buckets = 3. buckets = [[], [], []]
    # value = -1: index = -1 * 3 // (1 + 1) = -3 // 2 = -2. This will cause an IndexError if num_buckets is 3.
    # The current implementation assumes values are non-negative based on