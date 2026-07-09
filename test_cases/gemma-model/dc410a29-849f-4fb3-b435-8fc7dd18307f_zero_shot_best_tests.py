import pytest
from source_module import stalin_sort

def test_stalin_sort_example_1():
    """Tests the first example provided in the docstring."""
    sequence = [4, 3, 5, 2, 1, 7]
    expected = [4, 5, 7]
    assert stalin_sort(sequence) == expected

def test_stalin_sort_example_2_sorted():
    """Tests a list that is already sorted."""
    sequence = [1, 2, 3, 4]
    expected = [1, 2, 3, 4]
    assert stalin_sort(sequence) == expected

def test_stalin_sort_example_3_duplicates():
    """Tests a list with duplicate elements."""
    sequence = [4, 5, 5, 2, 3]
    expected = [4, 5, 5]
    assert stalin_sort(sequence) == expected

def test_stalin_sort_example_4_mixed():
    """Tests a mixed sequence with several discarded elements."""
    sequence = [6, 11, 12, 4, 1, 5]
    expected = [6, 11, 12]
    assert stalin_sort(sequence) == expected

def test_stalin_sort_example_5_many_discarded():
    """Tests a sequence where only the first element remains."""
    sequence = [5, 0, 4, 3]
    expected = [5]
    assert stalin_sort(sequence) == expected

def test_stalin_sort_example_6_reverse_sorted():
    """Tests a strictly decreasing sequence."""
    sequence = [5, 4, 3, 2, 1]
    expected = [5]
    assert stalin_sort(sequence) == expected

def test_stalin_sort_example_7_fully_sorted():
    """Tests a fully sorted sequence of positive integers."""
    sequence = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    assert stalin_sort(sequence) == expected

def test_stalin_sort_example_8_mixed_with_gaps():
    """Tests a sequence with an increasing trend followed by a drop."""
    sequence = [1, 2, 8, 7, 6]
    expected = [1, 2, 8]
    assert stalin_sort(sequence) == expected

def test_stalin_sort_empty_list():
    """Tests the edge case of an empty input list."""
    sequence = []
    # Based on the implementation: result = [sequence[0]] will raise IndexError.
    # We must test this behavior or assume valid input based on type hint list[int].
    # Since the implementation relies on sequence[0], we test for the expected crash if the input is empty.
    with pytest.raises(IndexError):
        stalin_sort(sequence)

def test_stalin_sort_single_element():
    """Tests the edge case of a list containing only one element."""
    sequence = [42]
    expected = [42]
    assert stalin_sort(sequence) == expected

def test_stalin_sort_all_equal():
    """Tests a sequence where all elements are equal."""
    sequence = [7, 7, 7, 7]
    expected = [7, 7, 7, 7]
    assert stalin_sort(sequence) == expected

def test_stalin_sort_negative_numbers():
    """Tests behavior with negative numbers."""
    sequence = [-5, -2, -10, -1]
    # -5 is kept. -2 >= -5 (kept). -10 < -2 (discarded). -1 >= -2 (kept).
    expected = [-5, -2, -1]
    assert stalin_sort(sequence) == expected

def test_stalin_sort_mixed_positive_negative():
    """Tests a sequence mixing positive and negative numbers."""
    sequence = [10, -5, 2, 15, -1]
    # 10 is kept. -5 < 10 (discarded). 2 < 10 (discarded). 15 >= 10 (kept). -1 < 15 (discard