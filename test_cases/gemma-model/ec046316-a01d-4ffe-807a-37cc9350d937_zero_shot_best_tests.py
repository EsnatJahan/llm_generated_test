import pytest
from source_module import alternative_list_arrange

def test_alternative_list_arrange_first_longer(caplog):
    """
    Tests the case where the first list is longer than the second list,
    based on the first doctest example.
    """
    first_list = [1, 2, 3, 4, 5]
    second_list = ["A", "B", "C"]
    expected = [1, 'A', 2, 'B', 3, 'C', 4, 5]
    result = alternative_list_arrange(first_list, second_list)
    assert result == expected

def test_alternative_list_arrange_second_longer(caplog):
    """
    Tests the case where the second list is longer than the first list,
    based on the second doctest example.
    """
    first_list = ["A", "B", "C"]
    second_list = [1, 2, 3, 4, 5]
    expected = ['A', 1, 'B', 2, 'C', 3, 4, 5]
    result = alternative_list_arrange(first_list, second_list)
    assert result == expected

def test_alternative_list_arrange_different_types_and_values(caplog):
    """
    Tests a case with different types (strings and integers) and different values,
    based on the third doctest example.
    """
    first_list = ["X", "Y", "Z"]
    second_list = [9, 8, 7, 6]
    expected = ['X', 9, 'Y', 8, 'Z', 7, 6]
    result = alternative_list_arrange(first_list, second_list)
    assert result == expected

def test_alternative_list_arrange_first_list_much_longer(caplog):
    """
    Tests a case where the first list is significantly longer than the second list.
    """
    first_list = [10, 20, 30, 40, 50, 60]
    second_list = [0, 1]
    # abs_length will be 6
    expected = [10, 0, 20, 1, 30, 40, 50, 60]
    result = alternative_list_arrange(first_list, second_list)
    assert result == expected

def test_alternative_list_arrange_empty_second_list(caplog):
    """
    Tests the edge case where the second input list is empty,
    based on the fourth doctest example.
    """
    first_list = [1, 2, 3, 4, 5]
    second_list = []
    expected = [1, 2, 3, 4, 5]
    result = alternative_list_arrange(first_list, second_list)
    assert result == expected

def test_alternative_list_arrange_empty_first_list(caplog):
    """
    Tests the edge case where the first input list is empty.
    abs_length will be 0.
    """
    first_list = []
    second_list = [1, 2, 3]
    expected = []
    result = alternative_list_arrange(first_list, second_list)
    assert result == expected

def test_alternative_list_arrange_both_lists_empty(caplog):
    """
    Tests the edge case where both input lists are empty.
    abs_length will be 0.
    """
    first_list = []
    second_list = []
    expected = []
    result = alternative_list_arrange(first_list, second_list)
    assert result == expected

def test_alternative_list_arrange_lists_of_same_length(caplog):
    """
    Tests the case where both lists have the same length.
    """
    first_list = [10, 20]
    second_list = ['a', 'b']
    # abs_length will be 2
    expected = [10, 'a', 20, 'b']
    result = alternative_list_arrange(first_list, second_list)
    assert result == expected

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import alternative_list_arrange

def test_doctest_case_1_first_longer():
    """
    Test case derived from doctest: first_input_list is longer than second_input_list.
    Expected: [1, 'A', 2, 'B', 3, 'C', 4, 5]
    """
    first_list = [1, 2, 3, 4, 5]
    second_list = ["A", "B", "C"]
    expected = [1, 'A', 2, 'B', 3, 'C', 4, 5]
    assert alternative_list_arrange(first_list, second_list) == expected

def test_doctest_case_2_second_longer():
    """
    Test case derived from doctest: second_input_list is longer than first_input_list.
    Expected: ['A', 1, 'B', 2, 'C', 3, 4, 5]
    """
    first_list = ["A", "B", "C"]
    second_list = [1, 2, 3, 4, 5]
    expected = ['A', 1, 'B', 2, 'C', 3, 4, 5]
    assert alternative_list_arrange(first_list, second_list) == expected

def test_doctest_case_3_different_types_and_values():
    """
    Test case derived from doctest: testing mixed types and specific values.
    Expected: ['X', 9, 'Y', 8, 'Z', 7, 6]
    """
    first_list = ["X", "Y", "Z"]
    second_list = [9, 8, 7, 6]
    expected = ['X', 9, 'Y', 8, 'Z', 7, 6]
    assert alternative_list_arrange(first_list, second_list) == expected

def test_doctest_case_4_empty_second_list():
    """
    Test case derived from doctest: second_input_list is empty.
    Expected: [1, 2, 3, 4, 5]
    """
    first_list = [1, 2, 3, 4, 5]
    second_list = []
    expected = [1, 2, 3, 4, 5]
    assert alternative_list_arrange(first_list, second_list) == expected

def test_edge_case_first_empty_list():
    """
    FIX: The previous failing test 'test_alternative_list_arrange_empty_first_list' failed.
    If the first list is empty, the result should only contain elements from the second list,
    up to the length of the second list (since abs_length will be len(second_list)).
    """
    first_list = []
    second_list = [10, 20, 30]
    # abs_length = 3. Loop runs for char_count = 0, 1, 2.
    # char_count < len(first_list) (0 < 0) is False.
    # char_count < len(second_list) is True.
    # Expected: [10, 20, 30]
    expected = [10, 20, 30]
    assert alternative_list_arrange(first_list, second_list) == expected

def test_edge_case_both_lists_empty():
    """
    Test case derived from doctest: both input lists are empty.
    Expected: []
    """
    first_list = []
    second_list = []
    expected = []
    assert alternative_list_arrange(first_list, second_list) == expected

def test_edge_case_first_and_second_lists_equal_length():
    """
    Test case: Both lists have the same length. The logic should interleave them.
    Test case: [1, 2], ["A", "B"] -> [1, 'A', 2, 'B']
    """
    first_list = [1, 2]
    second_list = ["A", "B"]