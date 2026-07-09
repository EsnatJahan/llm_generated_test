import pytest
from sys import maxsize
from source_module import array_equalization

def test_array_equalization_known_case_1():
    """Tests the first known example case from the docstring."""
    vector = [1, 1, 6, 2, 4, 6, 5, 1, 7, 2, 2, 1, 7, 2, 2]
    step_size = 4
    expected_result = 4
    assert array_equalization(vector, step_size) == expected_result

def test_array_equalization_known_case_2():
    """Tests the second known example case from the docstring."""
    vector = [22, 81, 88, 71, 22, 81, 632, 81, 81, 22, 92]
    step_size = 2
    expected_result = 5
    assert array_equalization(vector, step_size) == expected_result

def test_array_equalization_all_same_elements():
    """Tests the case where all elements are already the same."""
    vector = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    step_size = 5
    expected_result = 0
    assert array_equalization(vector, step_size) == expected_result

def test_array_equalization_adjacent_duplicates():
    """Tests a case with adjacent duplicates."""
    vector = [22, 22, 22, 33, 33, 33]
    step_size = 2
    expected_result = 2
    assert array_equalization(vector, step_size) == expected_result

def test_array_equalization_step_size_zero_raises_value_error():
    """Tests that a step size of 0 raises a ValueError."""
    vector = [1, 2, 3]
    step_size = 0
    with pytest.raises(ValueError, match="Step size must be positive and non-zero."):
        array_equalization(vector, step_size)

def test_array_equalization_step_size_negative_raises_value_error():
    """Tests that a negative step size raises a ValueError."""
    vector = [1, 2, 3]
    step_size = -1
    with pytest.raises(ValueError, match="Step size must be positive and non-zero."):
        array_equalization(vector, step_size)

def test_array_equalization_step_size_float_raises_value_error():
    """Tests that a float step size raises a ValueError."""
    vector = [1, 2, 3]
    step_size = 0.5
    with pytest.raises(ValueError, match="Step size must be an integer."):
        array_equalization(vector, step_size)

def test_array_equalization_step_size_maxsize():
    """Tests the boundary condition where step_size is maxsize."""
    vector = [1, 2, 3]
    step_size = maxsize
    expected_result = 1
    assert array_equalization(vector, step_size) == expected_result

def test_array_equalization_single_element_vector():
    """Tests an edge case with a vector containing only one element."""
    vector = [5]
    step_size = 2
    expected_result = 0
    assert array_equalization(vector, step_size) == expected_result

def test_array_equalization_vector_with_large_step():
    """Tests a case where step_size is larger than the vector length."""
    vector = [1, 2, 3]
    step_size = 10
    # Unique elements: {1, 2, 3}.
    # For element 1: updates = 1 (at index 1, 2, 3)
    # For element 2: updates = 1 (at index 0, 1, 2)
    # For element 3: updates = 1 (at index 0, 1, 2)
    # Min updates should be 1.
    expected_result = 1