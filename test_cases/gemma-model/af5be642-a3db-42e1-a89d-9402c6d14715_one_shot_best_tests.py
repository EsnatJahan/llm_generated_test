import pytest
from source_module import bucket_sort, next_sort

def test_next_sort_empty_list():
    """Test next_sort with an empty list."""
    assert next_sort([]) == []

def test_next_sort_sorted_list():
    """Test next_sort with an already sorted list."""
    input_list = [1, 2, 3, 4, 5]
    assert next_sort(input_list[:]) == [1, 2, 3, 4, 5]

def test_next_sort_reverse_sorted_list():
    """Test next_sort with a reverse sorted list."""
    input_list = [5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5]
    assert next_sort(input_list[:]) == expected

def test_next_sort_unsorted_list():
    """Test next_sort with a general unsorted list."""
    input_list = [3, 1, 4, 1, 5, 9, 2, 6]
    expected = [1, 1, 2, 3, 4, 5, 6, 9]
    assert next_sort(input_list[:]) == expected

def test_next_sort_list_with_duplicates():
    """Test next_sort with a list containing duplicate elements."""
    input_list = [4, 1, 4, 2]
    expected = [1, 2, 4, 4]
    assert next_sort(input_list[:]) == expected

def test_next_sort_single_element():
    """Test next_sort with a list containing only one element."""
    input_list = [42]
    assert next_sort(input_list[:]) == [42]

def test_bucket_sort_simple_case():
    """Test bucket_sort with a simple, small, and evenly distributed list."""
    arr = [1, 2, 3, 4, 5]
    # len(arr) = 5. num_buckets = 5. max(arr) + 1 = 6.
    # Index calculation: index = value * 5 // 6
    # 1 -> 5 // 6 = 0. Bucket 0: [1]
    # 2 -> 10 // 6 = 1. Bucket 1: [2]
    # 3 -> 15 // 6 = 2. Bucket 2: [3]
    # 4 -> 20 // 6 = 3. Bucket 3: [4]
    # 5 -> 25 // 6 = 4. Bucket 4: [5]
    # Expected result: [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    assert bucket_sort(arr) == expected

def test_bucket_sort_case_with_large_range():
    """Test bucket_sort with a list spanning a larger range."""
    arr = [10, 5, 20, 15]
    # len(arr) = 4. num_buckets = 4. max(arr) + 1 = 21.
    # Index calculation: index = value * 4 // 21
    # 10 -> 40 // 21 = 1. Bucket 1: [10]
    # 5 -> 20 // 21 = 0. Bucket 0: [5]
    # 20 -> 80 // 21 = 3. Bucket 3: [20]
    # 15 -> 60 // 21 = 2. Bucket 2: [15]
    # Expected buckets: B0: [5], B1: [10], B2: [15], B3: [20]
    # Expected result: [5, 10, 15, 20]
    expected = [5, 10, 15, 20]
    assert bucket_sort(arr) == expected

def test_bucket_sort_case_with_duplicates():
    """Test bucket_sort with a list containing duplicate elements."""
    arr = [3, 1, 3, 2]
    # len(