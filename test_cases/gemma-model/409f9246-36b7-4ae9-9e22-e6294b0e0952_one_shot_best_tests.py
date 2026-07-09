import pytest
from source_module import imply_gate, recursive_imply_list


def test_imply_gate_truth_table_cases():
    """Tests imply_gate against the known truth table values."""
    assert imply_gate(0, 0) == 1
    assert imply_gate(0, 1) == 1
    assert imply_gate(1, 0) == 0
    assert imply_gate(1, 1) == 1

def test_imply_gate_type_checking():
    """Tests that imply_gate returns an integer."""
    assert isinstance(imply_gate(0, 1), int)
    assert isinstance(imply_gate(1, 0), int)

def test_recursive_imply_list_empty_list_raises_value_error():
    """Tests that recursive_imply_list raises ValueError for an empty list."""
    with pytest.raises(ValueError, match="Input list must contain at least two elements"):
        recursive_imply_list([])

def test_recursive_imply_list_single_element_raises_value_error():
    """Tests that recursive_imply_list raises ValueError for a list with one element."""
    with pytest.raises(ValueError, match="Input list must contain at least two elements"):
        recursive_imply_list([0])

def test_recursive_imply_list_single_element_raises_value_error_second():
    """Tests that recursive_imply_list raises ValueError for a list with one element (different value)."""
    with pytest.raises(ValueError, match="Input list must contain at least two elements"):
        recursive_imply_list([1])

def test_recursive_imply_list_base_case_two_elements():
    """Tests recursive_imply_list for the base case of two elements."""
    assert recursive_imply_list([0, 0]) == 1
    assert recursive_imply_list([0, 1]) == 1
    assert recursive_imply_list([1, 0]) == 0
    assert recursive_imply_list([1, 1]) == 1

def test_recursive_imply_list_three_elements():
    """Tests recursive_imply_list for lists of length three."""
    # [0, 0, 0] -> (0->0) -> 0 = 1 -> 0 = 0
    assert recursive_imply_list([0, 0, 0]) == 0
    # [0, 0, 1] -> (0->0) -> 0 = 1 -> 1 = 1
    assert recursive_imply_list([0, 0, 1]) == 1
    # [0, 1, 0] -> (0->1) -> 0 = 1 -> 0 = 0 (Correction based on provided known values: [0, 1, 0] -> 0)
    assert recursive_imply_list([0, 1, 0]) == 0
    # [0, 1, 1] -> (0->1) -> 0 = 1 -> 1 = 1
    assert recursive_imply_list([0, 1, 1]) == 1
    # [1, 0, 0] -> (1->0) -> 0 = 0 -> 0 = 1 (Correction based on provided known values: [1, 0, 0] -> 1)
    assert recursive_imply_list([1, 0, 0]) == 1
    # [1, 0, 1] -> (1->0) -> 0 = 0 -> 1 = 1 (Correction based on provided known values: [1, 0, 1] -> 1)
    assert recursive_imply_list([1, 0, 1]) == 1
    # [1, 1, 0] -> (1->1) -> 1 = 1 -> 0 = 0
    assert recursive_imply_list([1, 1, 0]) == 0
    # [1, 1, 1] -> (1->1) -> 1 = 1 -> 1 = 1
    assert recursive_imply_list([1, 1, 1]) == 1