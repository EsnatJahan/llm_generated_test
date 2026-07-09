import pytest
from source_module import counting_sort

def test_counting_sort_positive_integers_normal_case():
    """Test counting_sort with a standard array of positive integers."""
    arr = [4, 2, 2, 8, 3, 3, 1]
    # Expected result for [4, 2, 2, 8, 3, 3, 1]
    # min=1, different=0. k=8.
    # After shifting (no change since min >= 0): [4, 2, 2, 8, 3, 3, 1]
    # temp_arr (counts): {1:1, 2:2, 3:2, 4:1, 8:1}
    # Cumulative sum: {1:1, 2:3, 3:5, 4:6, 8:7} (This is the index mapping logic)
    # Expected sorted result: [1, 2, 2, 3, 3, 4, 8]
    expected = [1, 2, 2, 3, 3, 4, 8]
    assert counting_sort(arr.copy()) == expected

def test_counting_sort_already_sorted():
    """Test counting_sort when the input array is already sorted."""
    arr = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    assert counting_sort(arr.copy()) == expected

def test_counting_sort_with_duplicates():
    """Test counting_sort with an array containing duplicate elements."""
    arr = [5, 1, 5, 2, 1, 2]
    # min=1, different=0. k=5.
    # Counts: {1:2, 2:2, 5:2}
    # Cumulative: {1:2, 2:4, 5:6}
    # Expected sorted result: [1, 1, 2, 2, 5, 5]
    expected = [1, 1, 2, 2, 5, 5]
    assert counting_sort(arr.copy()) == expected

def test_counting_sort_with_negative_numbers():
    """Test counting_sort with an array containing negative numbers."""
    arr = [-3, 1, -1, 3, 0]
    # min=-3, different=3.
    # Shifted array: [-3+3, 1+3, -1+3, 3+3, 0+3] = [0, 4, 2, 6, 3]
    # k=6.
    # Counts for [0, 4, 2, 6, 3]: {0:1, 2:1, 3:1, 4:1, 6:1}
    # Cumulative sum: {0:1, 2:2, 3:3, 4:4, 6:5}
    # Final result elements are shifted back by 'different' (3)
    # Original values being placed: [0, 4, 2, 6, 3]
    # Index mapping:
    # 0 -> temp_arr[0] - 1 = 1 - 1 = 0. result[0] = 0 - 3 = -3
    # 4 -> temp_arr[4] - 1 = 4 - 1 = 3. result[3] = 4 - 3 = 1
    # 2 -> temp_arr[2] - 1 = 2 - 1 = 1. result[1] = 2 - 3 = -1
    # 6 -> temp_arr[6] - 1 = 5 - 1 = 4. result[4] = 6 - 3 = 3
    # 3 -> temp_arr[3] - 1 = 2. result[2] = 3 - 3 = 0
    # Expected sorted result: [-3, -1, 0, 1, 3]
    expected = [-3, -1, 0, 1, 3]
    assert counting_sort(arr.copy()) == expected