from PIL import Image
import pytest
import numpy as np
from source_module import maxpooling, avgpooling

def test_maxpooling_sample_case_1():
    """Tests maxpooling with the first sample input and parameters."""
    input_arr = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
    expected_output = np.array([[ 6.,  8.], [14., 16.]])
    result = maxpooling(input_arr, 2, 2)
    np.testing.assert_array_equal(result, expected_output)

def test_maxpooling_sample_case_2():
    """Tests maxpooling with the second sample input and parameters."""
    input_arr = [[147, 180, 122], [241, 76, 32], [126, 13, 157]]
    expected_output = np.array([[241., 180.], [241., 157.]])
    result = maxpooling(input_arr, 2, 1)
    np.testing.assert_array_equal(result, expected_output)

def test_maxpooling_edge_case_stride_one():
    """Tests maxpooling with stride 1."""
    input_arr = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    # size=2, stride=1. Output shape: (3 - 2) // 1 + 1 = 2
    # Output[0, 0] = max([[1, 2], [4, 5]]) = 5
    # Output[0, 1] = max([[2, 3], [5, 6]]) = 6
    # Output[1, 0] = max([[4, 5], [7, 8]]) = 8
    # Output[1, 1] = max([[5, 6], [8, 9]]) = 9
    expected_output = np.array([[5., 6.], [8., 9.]])
    result = maxpooling(input_arr, 2, 1)
    np.testing.assert_array_equal(result, expected_output)

def test_maxpooling_boundary_condition_no_overlap():
    """Tests maxpooling where size is larger than the dimension, resulting in zero output shape."""
    input_arr = [[1, 2], [3, 4]]
    # size=3, stride=1. maxpool_shape = (2 - 3) // 1 + 1 = 0
    # The loop condition `while i < arr.shape[0]` and `if i + size > arr.shape[0]` should handle this.
    # If maxpool_shape is 0, np.zeros((0, 0)) is returned.
    result = maxpooling(input_arr, 3, 1)
    assert result.shape == (0, 0)

def test_maxpooling_input_validation_non_square():
    """Tests that maxpooling raises ValueError for non-square input."""
    input_arr = [[1, 2, 3], [4, 5, 6]]
    with pytest.raises(ValueError, match="The input array is not a square matrix"):
        maxpooling(input_arr, 2, 1)

def test_maxpooling_input_type_conversion():
    """Tests that maxpooling handles list input by converting it to np.ndarray."""
    input_list = [[1, 2], [3, 4]]
    result = maxpooling(input_list, 2, 1)
    assert isinstance(result, np.ndarray)
    assert result.shape == (1, 1) # (2-2)//1 + 1 = 1

def test_avgpooling_sample_case_1():
    """Tests avgpooling with the first sample input and parameters."""
    input_arr = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]

# --- New tests from Iteration 2 ---
from PIL import Image
import pytest
from unittest.mock import patch
import numpy as np
from source_module import maxpooling, avgpooling

def test_maxpooling_doc_example_1():
    """
    Test maxpooling with the first example from the docstring to ensure correctness.
    This covers the main logic path for maxpooling.
    """
    # Input: [[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16]], size=2, stride=2
    input_arr = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
    expected_output = np.array([[6., 8.], [14., 16.]])
    result = maxpooling(input_arr, 2, 2)
    assert np.array_equal(result, expected_output)

def test_maxpooling_doc_example_2():
    """
    Test maxpooling with the second example from the docstring to ensure correctness.
    This covers another main logic path for maxpooling.
    """
    # Input: [[147, 180, 122],[241, 76, 32],[126, 13, 157]], size=2, stride=1
    input_arr = [[147, 180, 122], [241, 76, 32], [126, 13, 157]]
    expected_output = np.array([[241., 180.], [241., 157.]])
    result = maxpooling(input_arr, 2, 1)
    assert np.array_equal(result, expected_output)

def test_maxpooling_edge_case_stride_one():
    """
    Test maxpooling with stride=1, which tests the shifting logic thoroughly.
    This helps cover the loop structure and index management.
    """
    # Input: [[1, 2, 3], [4, 5, 6], [7, 8, 9]] (3x3), size=2, stride=1
    input_arr = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    # Output shape: (3 - 2) // 1 + 1 = 2. Output is 2x2.
    # (0,0): max([[1,2],[4,5]]) = 5
    # (0,1): max([[2,3],[5,6]]) = 6
    # (1,0): max([[4,5],[7,8]]) = 8
    # (1,1): max([[5,6],[8,9]]) = 9
    expected_output = np.array([[5., 6.], [8., 9.]])
    result = maxpooling(input_arr, 2, 1)
    assert np.array_equal(result, expected_output)

def test_maxpooling_boundary_condition_no_overlap():
    """
    Test a boundary condition where pooling size is large relative to the input,
    resulting in a small or zero output shape, or where the loop breaks early.
    This targets the break conditions inside the while loops.
    """
    # Input: 2x2, size=3, stride=1. maxpool_shape = (2 - 3) // 1 + 1 = 0.
    input_arr = [[1, 2], [3, 4]]
    # Since maxpool_shape will be 0, updated_arr will be 0x0 if calculation is strictly followed,
    # but the code initializes based on maxpool_shape.
    # (2 - 3) // 1 + 1 = -1 + 1 = 0. np.zeros((0, 0)) is created.
    # The loop condition i < arr.shape[0] (i < 2) will run.
    # i=0: i+size (3) > arr.shape[0] (2). Break.
    expected_output = np.zeros((0, 0))