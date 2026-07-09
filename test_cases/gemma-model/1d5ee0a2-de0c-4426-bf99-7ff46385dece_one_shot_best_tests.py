import pytest
from source_module import counting_sort

def test_counting_sort_positive_integers_normal_case():
    """Test counting_sort with a standard array of positive integers."""
    arr = [4, 2, 2, 8, 3, 3, 1]
    # Expected result calculation:
    # m = 1, different = 0
    # arr becomes [3, 1, 1, 7, 2, 2, 0] (after adding -m = -1, then adding -m = 1) -> Wait, the logic is: arr[i] += -m. If m=1, arr[i] += -1.
    # Original: [4, 2, 2, 8, 3, 3, 1]
    # After arr[i] += -m (-1): [3, 1, 1, 7, 2, 2, 0]
    # k = 7
    # temp_arr (counts): [0, 1, 3, 3, 1, 0, 0, 1] (for values 0 to 7)
    # Cumulative sum: [0, 1, 4, 7, 8, 8, 8, 9]
    # Final placement:
    # i=6, arr[6]=0. result[temp_arr[0]-1] = 0. temp_arr[0] becomes -1.
    # i=5, arr[5]=2. result[temp_arr[2]-1] = 2. temp_arr[2] becomes 3-1=2.
    # i=4, arr[4]=2. result[temp_arr[2]-1] = 2. temp_arr[2] becomes 2-1=1.
    # i=3, arr[3]=7. result[temp_arr[7]-1] = 7. temp_arr[7] becomes 1-1=0.
    # i=2, arr[2]=1. result[temp_arr[1]-1] = 1. temp_arr[1] becomes 1-1=0.
    # i=1, arr[1]=1. result[temp_arr[1]-1] = 1. temp_arr[1] becomes 0-1=-1. (Error in manual trace, let's rely on expected sorted result)
    # Sorted input: [1, 2, 2, 3, 3, 4, 8]
    expected = [1, 2, 2, 3, 3, 4, 8]
    assert counting_sort(arr.copy()) == expected

def test_counting_sort_already_sorted():
    """Test counting_sort when the input array is already sorted."""
    arr = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    assert counting_sort(arr.copy()) == expected

def test_counting_sort_with_duplicates():
    """Test counting_sort with multiple duplicate elements."""
    arr = [5, 2, 5, 1, 2]
    expected = [1, 2, 2, 5, 5]
    assert counting_sort(arr.copy()) == expected

def test_counting_sort_with_negative_numbers():
    """Test counting_sort with negative numbers, ensuring offset logic works."""
    arr = [-3, 1, -1, 3, 0]
    # m = -3, different = 3
    # arr becomes: [-3+3, 1+3, -1+3, 3+3, 0+3] = [0, 4, 2, 6, 3]
    # k = 6
    # temp_arr (counts for [0, 4, 2, 6, 3]): [1, 0, 1, 0, 1, 1, 1] (for values 0 to 6)
    # Cumulative sum: [1, 1, 2, 2, 3, 4, 5]
    # Final placement (using original values adjusted by 'different' = 3):
    # Original values adjusted: [0, 4, 2, 6, 3]
    # i=4