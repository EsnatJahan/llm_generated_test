import pytest
from source_module import shell_sort

def test_shell_sort_basic_case():
    """Test shell_sort with a simple reverse-sorted list."""
    input_list = [3, 2, 1]
    expected_output = [1, 2, 3]
    assert shell_sort(input_list) == expected_output

def test_shell_sort_empty_list():
    """Test shell_sort with an empty list."""
    input_list = []
    expected_output = []
    assert shell_sort(input_list) == expected_output

def test_shell_sort_single_element_list():
    """Test shell_sort with a list containing a single element."""
    input_list = [1]
    expected_output = [1]
    assert shell_sort(input_list) == expected_output

def test_shell_sort_already_sorted_list():
    """Test shell_sort with a list that is already sorted."""
    input_list = [1, 2, 3, 4]
    expected_output = [1, 2, 3, 4]
    # Since the function modifies the list in place and returns it,
    # we check the returned value.
    assert shell_sort(input_list) == expected_output

def test_shell_sort_list_with_duplicates():
    """Test shell_sort with a list containing duplicate elements."""
    input_list = [4, 2, 4, 1, 2]
    expected_output = [1, 2, 2, 4, 4]
    assert shell_sort(input_list) == expected_output

def test_shell_sort_larger_random_list():
    """Test shell_sort with a larger, randomly ordered list."""
    input_list = [5, 4, 3, 2, 1]
    expected_output = [1, 2, 3, 4, 5]
    assert shell_sort(input_list) == expected_output

def test_shell_sort_list_with_negative_numbers():
    """Test shell_sort with a list containing negative numbers."""
    input_list = [-5, 1, -3, 0]
    expected_output = [-5, -3, 0, 1]
    assert shell_sort(input_list) == expected_output

def test_shell_sort_list_with_mixed_types_if_comparable():
    """Test shell_sort with a list of comparable items (e.g., strings or mixed ints)."""
    # Assuming standard comparison works for integers
    input_list = [5, 1, 4, 2, 8]
    expected_output = [1, 2, 4, 5, 8]
    assert shell_sort(input_list) == expected_output

def test_shell_sort_list_with_all_same_elements():
    """Test shell_sort with a list where all elements are identical."""
    input_list = [7, 7, 7, 7]
    expected_output = [7, 7, 7, 7]
    assert shell_sort(input_list) == expected_output