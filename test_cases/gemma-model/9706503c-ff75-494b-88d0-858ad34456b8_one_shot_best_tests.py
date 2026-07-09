from __future__ import annotations
import pytest
from source_module import natural_sort

def test_natural_sort_example1_case():
    """Tests natural_sort with example1 provided in the docstring."""
    example1 = ['2 ft 7 in', '1 ft 5 in', '10 ft 2 in', '2 ft 11 in', '7 ft 6 in']
    expected = ['1 ft 5 in', '2 ft 7 in', '2 ft 11 in', '7 ft 6 in', '10 ft 2 in']
    assert natural_sort(example1) == expected

def test_natural_sort_example2_case():
    """Tests natural_sort with example2 provided in the docstring."""
    example2 = ['Elm11', 'Elm12', 'Elm2', 'elm0', 'elm1', 'elm10', 'elm13', 'elm9']
    expected = ['elm0', 'elm1', 'Elm2', 'elm9', 'elm10', 'Elm11', 'Elm12', 'elm13']
    assert natural_sort(example2) == expected

def test_natural_sort_already_sorted():
    """Tests natural_sort when the input list is already sorted naturally."""
    input_list = ['a', 'b1', 'b2', 'c']
    expected = ['a', 'b1', 'b2', 'c']
    assert natural_sort(input_list) == expected

def test_natural_sort_reverse_lexicographical():
    """Tests natural_sort where standard lexicographical sort differs from natural sort."""
    input_list = ['A10', 'A2', 'A1']
    # Standard sort: ['A1', 'A10', 'A2']
    # Natural sort: ['A1', 'A2', 'A10'] (since 1 < 2 < 10)
    expected = ['A1', 'A2', 'A10']
    assert natural_sort(input_list) == expected

def test_natural_sort_mixed_case_and_numbers():
    """Tests natural_sort with mixed casing and numeric components."""
    input_list = ['Item10', 'item2', 'Item1']
    # Expected order based on alphanum_key: ['Item1', 'item2', 'Item10']
    expected = ['Item1', 'item2', 'Item10']
    assert natural_sort(input_list) == expected

def test_natural_sort_empty_list():
    """Tests natural_sort with an empty list."""
    input_list = []
    expected = []
    assert natural_sort(input_list) == expected

def test_natural_sort_list_with_only_numbers():
    """Tests natural_sort with a list containing only numeric strings."""
    input_list = ['10', '2', '1']
    expected = ['1', '2', '10']
    assert natural_sort(input_list) == expected

def test_natural_sort_list_with_only_letters():
    """Tests natural_sort with a list containing only alphabetic strings."""
    input_list = ['apple', 'banana', 'cat']
    expected = ['apple', 'banana', 'cat']
    assert natural_sort(input_list) == expected

def test_natural_sort_with_mixed_alphanumeric_and_case():
    """Tests a complex mix of alphanumeric strings with different cases."""
    input_list = ['B10', 'a2', 'A1']
    # Keys: ['B', 10], ['a', 2], ['A', 1]
    # Sorted keys: ['A', 1], ['B', 10], ['a', 2] -> Wait, 'a' comes before 'B' lexicographically if case is preserved in split, but key uses lower() for non-digits.
    # Key for 'B10': ['B', 10]
    # Key for 'a2': ['a', 2]
    # Key for 'A1': ['A', 1]
    # Sorted keys based on Python's tuple comparison: ('A', 1), ('B', 10), ('a', 2)
    # Wait, the implementation uses s.lower() for non-digits.
    # Key for 'B10': ['B', 10]
    # Key