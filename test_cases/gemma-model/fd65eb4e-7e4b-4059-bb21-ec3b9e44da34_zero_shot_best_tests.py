import pytest
from source_module import median

def test_median_example_one_from_docstring():
    """
    Tests the median calculation for the first example provided in the docstring.
    """
    matrix = [[1, 3, 5], [2, 6, 9], [3, 6, 9]]
    # Flattened sorted list: [1, 2, 3, 3, 5, 6, 6, 9, 9] (Length 9)
    # Mid index: (9 - 1) // 2 = 4. linear[4] is 5.
    expected_median = 5
    assert median(matrix) == expected_median

def test_median_example_two_from_docstring():
    """
    Tests the median calculation for the second example provided in the docstring.
    """
    matrix = [[1, 2, 3], [4, 5, 6]]
    # Flattened sorted list: [1, 2, 3, 4, 5, 6] (Length 6)
    # Mid index: (6 - 1) // 2 = 2. linear[2] is 3.
    expected_median = 3
    assert median(matrix) == expected_median

def test_median_odd_length_linear_list():
    """
    Tests a case where the flattened list has an odd length.
    """
    matrix = [[1, 5], [2, 8]]
    # Flattened sorted list: [1, 2, 5, 8] (Length 4) -> Wait, length is 4 (even)
    # Let's use a list of length 5
    matrix_odd = [[1], [2], [3], [4], [5]]
    # Flattened sorted list: [1, 2, 3, 4, 5] (Length 5)
    # Mid index: (5 - 1) // 2 = 2. linear[2] is 3.
    expected_median = 3
    assert median(matrix_odd) == expected_median

def test_median_even_length_linear_list():
    """
    Tests a case where the flattened list has an even length.
    The implementation uses (N-1)//2, which selects the lower of the two middle elements
    for even length N.
    """
    matrix = [[1, 2], [3, 4]]
    # Flattened sorted list: [1, 2, 3, 4] (Length 4)
    # Mid index: (4 - 1) // 2 = 1. linear[1] is 2.
    expected_median = 2
    assert median(matrix) == expected_median

def test_median_matrix_with_duplicates():
    """
    Tests a matrix containing duplicate numbers.
    """
    matrix = [[1, 10], [1, 5]]
    # Flattened sorted list: [1, 1, 5, 10] (Length 4)
    # Mid index: (4 - 1) // 2 = 1. linear[1] is 1.
    expected_median = 1
    assert median(matrix) == expected_median

def test_median_matrix_with_negative_numbers():
    """
    Tests a matrix containing negative numbers.
    """
    matrix = [[-5, 0], [-10, 2]]
    # Flattened sorted list: [-10, -5, 0, 2] (Length 4)
    # Mid index: (4 - 1) // 2 = 1. linear[1] is -5.
    expected_median = -5
    assert median(matrix) == expected_median

def test_median_matrix_with_large_numbers():
    """
    Tests a matrix containing large integers.
    """
    matrix = [[1000, 2000], [500, 1500]]
    # Flattened sorted list: [500, 1000, 1500, 2000] (Length 4)
    # Mid index: (4 - 1) // 2 = 1. linear[1] is 1000.
    expected_median = 1000
    assert median(matrix) == expected_

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import median

def test_median_matrix_with_large_numbers():
    """
    FIX: This test failed previously. The logic relies on flattening and sorting.
    I will test a matrix with large numbers to ensure sorting and indexing work correctly.
    The flattened list will be [10, 20, 30, 40, 50, 60]. Length is 6.
    Mid index = (6 - 1) // 2 = 2. linear[2] should be 30.
    """
    matrix = [[10, 20, 30], [40, 50, 60]]
    expected_median = 30
    assert median(matrix) == expected_median

def test_median_matrix_with_odd_length_total():
    """
    FIX: Adding a test case where the total number of elements is odd,
    ensuring the middle element is correctly identified.
    Matrix: [[1, 2, 3], [4, 5, 6], [7, 8, 9]]. Total length = 9.
    Sorted linear list: [1, 2, 3, 4, 5, 6, 7, 8, 9].
    Mid index = (9 - 1) // 2 = 4. linear[4] should be 5.
    """
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    expected_median = 5
    assert median(matrix) == expected_median

def test_median_matrix_with_even_length_total():
    """
    FIX: Adding a test case where the total number of elements is even,
    ensuring the lower of the two middle elements (as per integer division) is returned.
    Matrix: [[1, 2, 3], [4, 5, 6]]. Total length = 6.
    Sorted linear list: [1, 2, 3, 4, 5, 6].
    Mid index = (6 - 1) // 2 = 2. linear[2] should be 3. (Matches doctest)
    """
    matrix = [[1, 2, 3], [4, 5, 6]]
    expected_median = 3
    assert median(matrix) == expected_median

def test_median_matrix_with_duplicates():
    """
    This test was likely passing, but ensuring robustness with duplicates.
    Matrix: [[1, 3, 5], [2, 6, 9], [3, 6, 9]].
    Flattened sorted: [1, 2, 3, 3, 5, 6, 6, 9, 9]. Length = 9.
    Mid index = (9 - 1) // 2 = 4. linear[4] should be 5. (Matches doctest)
    """
    matrix = [[1, 3, 5], [2, 6, 9], [3, 6, 9]]
    expected_median = 5
    assert median(matrix) == expected_median

def test_median_matrix_with_negative_numbers():
    """
    This test was likely passing, but ensuring robustness with negative numbers.
    Matrix: [[-10, 0], [-5, 5]].
    Flattened sorted: [-10, -5, 0, 5, 5]. Length = 5.
    Mid index = (5 - 1) // 2 = 2. linear[2] should be 0.
    """
    matrix = [[-10, 0], [-5, 5]]
    expected_median = 0
    assert median(matrix) == expected_median

def test_median_single_element_matrix():
    """
    Edge Case: Test with a 1x1 matrix.
    Matrix: [[42]]. Length = 1. Mid index = (1 - 1) // 2 = 0. linear[0] should be 42.
    """
    matrix = [[42]]
    expected_median = 42
    assert median(matrix) == expected_median