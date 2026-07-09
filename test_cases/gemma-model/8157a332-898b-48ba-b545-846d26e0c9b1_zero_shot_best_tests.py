from PIL import Image
import pytest
import numpy as np
from source_module import maxpooling, avgpooling

def test_maxpooling_basic_case():
    """Tests maxpooling with a standard 4x4 input, size=2, stride=2."""
    input_arr = [[1, 2, 3, 4],
                 [5, 6, 7, 8],
                 [9, 10, 11, 12],
                 [13, 14, 15, 16]]
    expected_output = np.array([[6., 8.],
                                [14., 16.]])
    result = maxpooling(input_arr, 2, 2)
    np.testing.assert_array_equal(result, expected_output)

def test_maxpooling_second_case():
    """Tests maxpooling with a different 3x3 input, size=2, stride=1."""
    input_arr = [[147, 180, 122],
                 [241, 76, 32],
                 [126, 13, 157]]
    expected_output = np.array([[241., 180.],
                                [241., 157.]])
    result = maxpooling(input_arr, 2, 1)
    np.testing.assert_array_equal(result, expected_output)

def test_maxpooling_edge_case_stride_equals_size():
    """Tests maxpooling where stride equals size (should result in a smaller output)."""
    input_arr = [[1, 2, 3, 4],
                 [5, 6, 7, 8],
                 [9, 10, 11, 12],
                 [13, 14, 15, 16]]
    # size=2, stride=2. Output shape: (4 - 2) // 2 + 1 = 1 + 1 = 2. Output is 2x2.
    expected_output = np.array([[6., 8.],
                                [14., 16.]])
    result = maxpooling(input_arr, 2, 2)
    np.testing.assert_array_equal(result, expected_output)

def test_maxpooling_boundary_case_stride_one():
    """Tests maxpooling with stride=1 to ensure correct boundary handling."""
    input_arr = [[1, 2, 3],
                 [4, 5, 6],
                 [7, 8, 9]]
    # size=2, stride=1. Output shape: (3 - 2) // 1 + 1 = 2. Output is 2x2.
    # (0,0): max([1,2],[4,5]) = 5
    # (0,1): max([2,3],[5,6]) = 6
    # (1,0): max([4,5],[7,8]) = 8
    # (1,1): max([5,6],[8,9]) = 9
    expected_output = np.array([[5., 6.],
                                [8., 9.]])
    result = maxpooling(input_arr, 2, 1)
    np.testing.assert_array_equal(result, expected_output)

def test_maxpooling_input_validation_non_square():
    """Tests that maxpooling raises ValueError for non-square input."""
    non_square_arr = [[1, 2], [3, 4, 5]]
    with pytest.raises(ValueError, match="The input array is not a square matrix"):
        maxpooling(non_square_arr, 2, 1)

def test_maxpooling_input_type_conversion():
    """Tests that maxpooling correctly handles list of lists input by converting to np.ndarray."""
    input_list = [[1, 2], [3, 4]]
    expected_output = np.array([[3., 4.]]) # size=2, stride=1. Shape (2-2)//1+1 = 1.
    result = maxpooling(input_list, 2, 1)
    np.testing.assert_array_equal(result, expected_output)

# --- New tests from Iteration 2 ---
from PIL import Image
import pytest
from unittest.mock import patch
import numpy as np
from source_module import maxpooling, avgpooling

def test_maxpooling_doc_example_1():
    """
    Test maxpooling with the first example provided in the docstring.
    This verifies the core logic for a standard 2x2 pooling with stride 2.
    """
    # FIX: Using list of lists as input, which the function converts to np.ndarray
    input_arr = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
    expected = np.array([[ 6.,  8.], [14., 16.]])
    result = maxpooling(input_arr, 2, 2)
    assert np.array_equal(result, expected)

def test_maxpooling_doc_example_2():
    """
    Test maxpooling with the second example provided in the docstring.
    This verifies the logic for a 2x2 pooling with stride 1.
    """
    # FIX: Using list of lists as input, which the function converts to np.ndarray
    input_arr = [[147, 180, 122], [241, 76, 32], [126, 13, 157]]
    expected = np.array([[241., 180.], [241., 157.]])
    result = maxpooling(input_arr, 2, 1)
    assert np.array_equal(result, expected)

def test_maxpooling_edge_case_stride_equals_size():
    """
    Test the edge case where pooling size equals stride (size=stride=2).
    This checks boundary conditions within the loop structure.
    """
    # Input size 4x4, size=2, stride=2. Output shape should be (4-2)//2 + 1 = 2.
    input_arr = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]])
    expected = np.array([[6., 8.], [14., 16.]])
    result = maxpooling(input_arr, 2, 2)
    assert np.array_equal(result, expected)

def test_maxpooling_boundary_case_stride_one():
    """
    Test maxpooling with stride=1 to ensure correct iteration and boundary handling.
    This covers the path where stride is 1.
    """
    # Input 3x3, size=2, stride=1. Output shape should be (3-2)//1 + 1 = 2.
    input_arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    # Expected calculation:
    # (0,0): max([[1,2],[4,5]]) = 5
    # (0,1): max([[2,3],[5,6]]) = 6
    # (1,0): max([[4,5],[7,8]]) = 8
    # (1,1): max([[5,6],[8,9]]) = 9
    expected = np.array([[5., 6.], [8., 9.]])
    result = maxpooling(input_arr, 2, 1)
    assert np.array_equal(result, expected)

def test_maxpooling_output_shape_calculation():
    """
    Test the calculation of the output shape for a case where the division is exact.
    This tests the formula: (arr.shape[0] - size) // stride + 1
    """
    # 6x6 input, size=2, stride=2. Output shape should be (6-2)//2 + 1 = 3.
    input_arr = np.arange(36).reshape(6, 6)
    expected_shape = (3, 3)
    result = maxpooling(input_arr, 2, 2)
    assert result.shape == expected_shape