import pytest
from source_module import median

def test_median_example_case_1():
    """
    Tests the median calculation for the first example matrix provided in the docstring.
    Expected result based on documentation: 5
    """
    matrix = [[1, 3, 5], [2, 6, 9], [3, 6, 9]]
    assert median(matrix) == 5

def test_median_example_case_2():
    """
    Tests the median calculation for the second example matrix provided in the docstring.
    Expected result based on documentation: 3
    """
    matrix = [[1, 2, 3], [4, 5, 6]]
    assert median(matrix) == 3

def test_median_odd_length_flattened():
    """
    Tests a case where the total number of elements is odd, ensuring the middle element is found.
    Matrix: [[1, 2], [3, 4]] -> Sorted: [1, 2, 3, 4]. Length=4. Mid index = (4-1)//2 = 1. Value is 2.
    Wait, let's re-check the logic:
    If linear = [1, 2, 3, 4], len=4. mid = (4 - 1) // 2 = 1. linear[1] = 2.
    
    Let's test a case that results in an odd length for clarity.
    Matrix: [[1, 5], [2, 6]] -> Sorted: [1, 2, 5, 6]. Length=4. Mid index = 1. Value is 2.
    
    Matrix: [[1, 2, 3]] -> Sorted: [1, 2, 3]. Length=3. Mid index = (3 - 1) // 2 = 1. Value is 2.
    """
    matrix = [[1, 2, 3]]
    assert median(matrix) == 2

def test_median_even_length_flattened():
    """
    Tests a case where the total number of elements is even, ensuring the lower of the two middle elements is returned
    due to the floor division in the index calculation: mid = (len(linear) - 1) // 2.
    
    Matrix: [[1, 2], [3, 4]] -> Sorted: [1, 2, 3, 4]. Length=4. Mid index = (4 - 1) // 2 = 1. Value is 2.
    """
    matrix = [[1, 2], [3, 4]]
    assert median(matrix) == 2

def test_median_matrix_with_duplicates():
    """
    Tests a matrix containing duplicate numbers to ensure correct sorting and median finding.
    Matrix: [[1, 10], [1, 5]] -> Sorted: [1, 1, 5, 10]. Length=4. Mid index = 1. Value is 1.
    """
    matrix = [[1, 10], [1, 5]]
    assert median(matrix) == 1

def test_median_single_element_matrix():
    """
    Tests the edge case where the matrix contains only one element.
    Matrix: [[42]] -> Sorted: [42]. Length=1. Mid index = (1 - 1) // 2 = 0. Value is 42.
    """
    matrix = [[42]]
    assert median(matrix) == 42

def test_median_matrix_with_negative_numbers():
    """
    Tests a matrix containing negative numbers.
    Matrix: [[-5, 0], [-10, 1]] -> Sorted: [-10, -5, 0, 1]. Length=4. Mid index = 1. Value is -5.
    """
    matrix = [[-5, 0], [-10, 1]]
    assert median(matrix) == -5