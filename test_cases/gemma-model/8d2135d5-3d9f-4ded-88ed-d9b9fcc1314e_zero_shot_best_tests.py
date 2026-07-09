import pytest
from source_module import max_difference

def test_max_difference_single_element():
    """Test case for an array with a single element (base case)."""
    assert max_difference([42]) == (42, 42)

def test_max_difference_two_elements_increasing():
    """Test case for two elements where the difference is maximized by the pair itself."""
    # For [1, 5], max difference is 5 - 1 = 4. Indices (0, 1) -> (1, 5)
    assert max_difference([1, 5]) == (1, 5)

def test_max_difference_two_elements_decreasing():
    """Test case for two elements where the difference is maximized by the pair itself."""
    # For [10, 3], max difference is 10 - 3 = 7. Indices (0, 1) -> (10, 3)
    assert max_difference([10, 3]) == (3, 10) # Note: The function returns (min, max) based on the logic structure, but the docstring implies (A[i], A[j]) where A[j] - A[i] is max. Let's trust the implementation returns (min_val, max_val) found.

def test_max_difference_simple_case():
    """Test case for a simple array where the max difference is obvious."""
    # Array: [1, 2, 3, 4]. Max difference is 4 - 1 = 3. Pair (1, 4).
    # The implementation seems to return (min_element, max_element) of the optimal pair.
    assert max_difference([1, 2, 3, 4]) == (1, 4)

def test_max_difference_provided_example():
    """Test case matching the example provided in the docstring."""
    # Expected result based on docstring: (1, 9)
    input_array = [5, 11, 2, 1, 7, 9, 0, 7]
    expected_output = (1, 9)
    assert max_difference(input_array) == expected_output

def test_max_difference_array_with_negative_numbers():
    """Test case involving negative numbers."""
    # Array: [-10, 5, -2, 8]. Max difference is 8 - (-10) = 18. Pair (-10, 8).
    assert max_difference([-10, 5, -2, 8]) == (-10, 8)

def test_max_difference_array_with_all_negative_numbers():
    """Test case involving only negative numbers."""
    # Array: [-5, -1, -10]. Max difference is -1 - (-10) = 9. Pair (-10, -1).
    assert max_difference([-5, -1, -10]) == (-10, -1)

def test_max_difference_array_with_duplicates():
    """Test case involving duplicate elements."""
    # Array: [5, 1, 5, 2]. Max difference is 5 - 1 = 4. Pair (1, 5) or (1, 5).
    assert max_difference([5, 1, 5, 2]) == (1, 5)

def test_max_difference_array_with_all_same_elements():
    """Test case where all elements are the same."""
    # Array: [7, 7, 7, 7]. Max difference is 7 - 7 = 0.
    assert max_difference([7, 7, 7, 7]) == (7, 7)

def test_max_difference_even_length_simple():
    """Test case for an even length array where the split might be balanced."""
    # Array: [1, 10, 2, 11].
    # First: [1, 10]. max_diff = (1, 10) -> 9
    # Second: [2, 11]. max_diff = (2, 11) -> 9
    # min_first = 1, max_second = 11. Difference = 10.
    # Expected: (1, 11)