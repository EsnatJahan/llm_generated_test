import pytest
from source_module import dutch_national_flag_sort

def test_dutch_national_flag_sort_empty_list():
    """Tests the algorithm with an empty input list."""
    assert dutch_national_flag_sort([]) == []

def test_dutch_national_flag_sort_single_element():
    """Tests the algorithm with a list containing a single element."""
    assert dutch_national_flag_sort([0]) == [0]
    assert dutch_national_flag_sort([1]) == [1]
    assert dutch_national_flag_sort([2]) == [2]

def test_dutch_national_flag_sort_known_case_1():
    """Tests a known complex case from the documentation."""
    input_seq = [2, 1, 0, 0, 1, 2]
    expected_output = [0, 0, 1, 1, 2, 2]
    assert dutch_national_flag_sort(input_seq) == expected_output

def test_dutch_national_flag_sort_known_case_2():
    """Tests another known complex case from the documentation."""
    input_seq = [0, 1, 1, 0, 1, 2, 1, 2, 0, 0, 0, 1]
    expected_output = [0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 2, 2]
    assert dutch_national_flag_sort(input_seq) == expected_output

def test_dutch_national_flag_sort_already_sorted():
    """Tests the algorithm when the input is already sorted (0, 1, 2)."""
    input_seq = [0, 1, 2, 0, 1, 2]
    expected_output = [0, 0, 1, 1, 2, 2]
    assert dutch_national_flag_sort(input_seq) == expected_output

def test_dutch_national_flag_sort_all_same_value():
    """Tests the algorithm when all elements are the same (e.g., all 0s)."""
    input_seq = [0, 0, 0, 0]
    expected_output = [0, 0, 0, 0]
    assert dutch_national_flag_sort(input_seq) == expected_output

def test_dutch_national_flag_sort_mixed_order():
    """Tests a sequence with a highly mixed order."""
    input_seq = [2, 0, 1, 2, 0, 1]
    expected_output = [0, 0, 1, 1, 2, 2]
    assert dutch_national_flag_sort(input_seq) == expected_output

def test_dutch_national_flag_sort_with_duplicates():
    """Tests a sequence with many duplicates."""
    input_seq = [1, 0, 2, 1, 0, 2, 0, 1, 2]
    expected_output = [0, 0, 0, 1, 1, 1, 2, 2, 2]
    assert dutch_national_flag_sort(input_seq) == expected_output

def test_dutch_national_flag_sort_with_boundary_values():
    """Tests a sequence containing only the boundary values 0, 1, and 2."""
    input_seq = [0, 2, 1, 0, 2, 1]
    expected_output = [0, 0, 1, 1, 2, 2]
    assert dutch_national_flag_sort(input_seq) == expected_output

def test_dutch_national_flag_sort_raises_value_error_for_out_of_range_positive():
    """Tests that a ValueError is raised if the sequence contains a value > 2."""
    with pytest.raises(ValueError) as excinfo:
        dutch_national_flag_sort([0, 1, 3, 2])
    assert "must contains only (0, 1, 2) values" in str(excinfo.value)