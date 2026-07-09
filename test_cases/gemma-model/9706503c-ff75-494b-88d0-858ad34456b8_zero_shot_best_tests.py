from __future__ import annotations
import pytest
from source_module import *

def test_natural_sort_example1_from_docstring():
    """Tests natural_sort with example1 provided in the docstring."""
    example1 = ['2 ft 7 in', '1 ft 5 in', '10 ft 2 in', '2 ft 11 in', '7 ft 6 in']
    expected = ['1 ft 5 in', '2 ft 7 in', '2 ft 11 in', '7 ft 6 in', '10 ft 2 in']
    assert natural_sort(example1) == expected

def test_natural_sort_example2_from_docstring():
    """Tests natural_sort with example2 provided in the docstring."""
    example2 = ['Elm11', 'Elm12', 'Elm2', 'elm0', 'elm1', 'elm10', 'elm13', 'elm9']
    expected = ['elm0', 'elm1', 'Elm2', 'elm9', 'elm10', 'Elm11', 'Elm12', 'elm13']
    assert natural_sort(example2) == expected

def test_natural_sort_empty_list():
    """Tests natural_sort with an empty list."""
    input_list = []
    expected = []
    assert natural_sort(input_list) == expected

def test_natural_sort_already_sorted():
    """Tests natural_sort with an already naturally sorted list."""
    input_list = ['a1', 'a2', 'b10', 'b2']
    expected = ['a1', 'a2', 'b2', 'b10']
    assert natural_sort(input_list) == expected

def test_natural_sort_reverse_sorted():
    """Tests natural_sort with a reverse naturally sorted list."""
    input_list = ['b10', 'b2', 'a2', 'a1']
    expected = ['a1', 'a2', 'b2', 'b10']
    assert natural_sort(input_list) == expected

def test_natural_sort_mixed_case_and_numbers():
    """Tests sorting with mixed casing and numeric parts."""
    input_list = ['Item10', 'item2', 'Item1', 'item100']
    # Expected based on alphanum_key:
    # 'Item1' -> ['item', 1]
    # 'item10' -> ['item', 10]
    # 'item100' -> ['item', 100]
    # 'item2' -> ['item', 2]
    expected = ['Item1', 'item2', 'Item10', 'item100']
    assert natural_sort(input_list) == expected

def test_natural_sort_only_numbers():
    """Tests sorting when all elements are purely numeric strings."""
    input_list = ['10', '2', '1']
    expected = ['1', '2', '10']
    assert natural_sort(input_list) == expected

def test_natural_sort_only_text_with_case_variation():
    """Tests sorting when only text parts vary in case."""
    input_list = ['Apple', 'apple', 'Banana', 'banana']
    # Expected: 'Apple' (A), 'apple' (a), 'Banana' (B), 'banana' (b)
    # Since the key uses .lower() for text parts, 'Apple' and 'apple' should group together based on the numeric part (which is empty).
    # The comparison relies on the first element of the key list.
    # Key for 'Apple': ['apple']
    # Key for 'apple': ['apple']
    # Key for 'Banana': ['banana']
    # Key for 'banana': ['banana']
    # Python's sort is stable, so the relative order of equal keys is preserved.
    expected = ['Apple', 'apple', 'Banana', 'banana']
    assert natural_sort(input_list) == expected

def test_natural_sort_complex_mixed_case_and_numbers():
    """Tests a more complex scenario combining numbers, case changes, and text."""
    input_list = ['file10.txt', 'file1.txt', 'File2.txt', 'file2.txt', 'file100.txt']
    # Keys derived: