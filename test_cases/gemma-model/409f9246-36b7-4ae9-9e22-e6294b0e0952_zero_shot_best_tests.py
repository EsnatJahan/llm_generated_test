import pytest
from source_module import imply_gate, recursive_imply_list

def test_imply_gate_truth_table_cases():
    """Test imply_gate against the defined truth table cases."""
    assert imply_gate(0, 0) == 1, "Test case (0, 0) failed"
    assert imply_gate(0, 1) == 1, "Test case (0, 1) failed"
    assert imply_gate(1, 0) == 0, "Test case (1, 0) failed"
    assert imply_gate(1, 1) == 1, "Test case (1, 1) failed"

def test_imply_gate_boundary_cases():
    """Test edge cases for imply_gate, focusing on input combinations."""
    # Test case where input_1 is 0 (should always be 1)
    assert imply_gate(0, 0) == 1
    assert imply_gate(0, 1) == 1
    # Test case where input_2 is 1 (should always be 1)
    assert imply_gate(1, 1) == 1
    # Test case where input_1 is 1 and input_2 is 0 (should be 0)
    assert imply_gate(1, 0) == 0

def test_recursive_imply_list_error_cases():
    """Test recursive_imply_list raises ValueError for lists with less than two elements."""
    with pytest.raises(ValueError, match="Input list must contain at least two elements"):
        recursive_imply_list([])
    with pytest.raises(ValueError, match="Input list must contain at least two elements"):
        recursive_imply_list([0])
    with pytest.raises(ValueError, match="Input list must contain at least two elements"):
        recursive_imply_list([1])

def test_recursive_imply_list_known_correct_values():
    """Test recursive_imply_list against all known correct values from documentation."""
    # Base case (length 2)
    assert recursive_imply_list([0, 0]) == 1
    assert recursive_imply_list([0, 1]) == 1
    assert recursive_imply_list([1, 0]) == 0
    assert recursive_imply_list([1, 1]) == 1

    # Longer sequences
    assert recursive_imply_list([0, 0, 0]) == 0
    assert recursive_imply_list([0, 0, 1]) == 1
    assert recursive_imply_list([0, 1, 0]) == 0
    assert recursive_imply_list([0, 1, 1]) == 1
    assert recursive_imply_list([1, 0, 0]) == 1
    assert recursive_imply_list([1, 0, 1]) == 1
    assert recursive_imply_list([1, 1, 0]) == 0
    assert recursive_imply_list([1, 1, 1]) == 1