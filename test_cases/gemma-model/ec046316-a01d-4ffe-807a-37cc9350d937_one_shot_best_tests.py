import pytest
from source_module import alternative_list_arrange

def test_alternative_list_arrange_first_longer():
    """Tests the case where the first list is longer than the second list."""
    first_list = [1, 2, 3, 4, 5]
    second_list = ["A", "B", "C"]
    expected = [1, 'A', 2, 'B', 3, 'C', 4, 5]
    assert alternative_list_arrange(first_list, second_list) == expected

def test_alternative_list_arrange_second_longer():
    """Tests the case where the second list is longer than the first list."""
    first_list = ["A", "B", "C"]
    second_list = [1, 2, 3, 4, 5]
    expected = ['A', 1, 'B', 2, 'C', 3, 4, 5]
    assert alternative_list_arrange(first_list, second_list) == expected

def test_alternative_list_arrange_different_types():
    """Tests arrangement with mixed integer and string types."""
    first_list = [1, 2, 3, 4, 5]
    second_list = ["A", "B", "C"]
    expected = [1, 'A', 2, 'B', 3, 'C', 4, 5]
    assert alternative_list_arrange(first_list, second_list) == expected

def test_alternative_list_arrange_different_types_reversed():
    """Tests arrangement with different types where the second list is longer."""
    first_list = ["A", "B", "C"]
    second_list = [1, 2, 3, 4, 5]
    expected = ['A', 1, 'B', 2, 'C', 3, 4, 5]
    assert alternative_list_arrange(first_list, second_list) == expected

def test_alternative_list_arrange_string_and_integer_reversed_order():
    """Tests arrangement with string and integer types where the second list contains integers."""
    first_list = ["X", "Y", "Z"]
    second_list = [9, 8, 7, 6]
    expected = ['X', 9, 'Y', 8, 'Z', 7, 6]
    assert alternative_list_arrange(first_list, second_list) == expected

def test_alternative_list_arrange_first_list_longer_with_different_elements():
    """Tests a case with different elements in the first list."""
    first_list = [10, 20, 30]
    second_list = ["a", "b"]
    # abs_length = 3
    # char_count=0: first[0]=10, second[0]='a' -> [10, 'a']
    # char_count=1: first[1]=20, second[1]='b' -> [10, 'a', 20, 'b']
    # char_count=2: first[2]=30, second exhausted -> [10, 'a', 20, 'b', 30]
    expected = [10, 'a', 20, 'b', 30]
    assert alternative_list_arrange(first_list, second_list) == expected

def test_alternative_list_arrange_empty_second_list():
    """Tests the edge case where the second input list is empty."""
    first_list = [1, 2, 3, 4, 5]
    second_list = []
    expected = [1, 2, 3, 4, 5]
    assert alternative_list_arrange(first_list, second_list) == expected

def test_alternative_list_arrange_empty_first_list():
    """Tests the edge case where the first input list is empty."""
    first_list = []
    second_list = [1, 2, 3]
    # abs_length = 3
    # char_count=0: first exhausted, second[0]=1 -> [1]
    # char_count=1: first exhausted, second[1]=2 -> [1, 2]
    # char_count=2: first exhausted, second[2]=3 -> [