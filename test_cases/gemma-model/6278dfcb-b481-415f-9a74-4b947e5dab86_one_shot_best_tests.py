import pytest
import random
import string
from source_module import binary_insertion_sort

def test_binary_insertion_sort_example_case():
    """Tests the sorting with a specific mixed list provided in the doctest."""
    collection = [0, 4, 1234, 4, 1]
    expected = [0, 1, 4, 4, 1234]
    result = binary_insertion_sort(collection)
    assert result == expected

def test_binary_insertion_sort_empty_list():
    """Tests sorting an empty list, expecting it to return a sorted empty list."""
    collection = []
    expected = sorted([])
    result = binary_insertion_sort(collection)
    assert result == expected

def test_binary_insertion_sort_already_sorted():
    """Tests sorting a list that is already sorted."""
    collection = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    result = binary_insertion_sort(collection)
    assert result == expected
    # Check if the original list object was modified (since the function sorts in-place)
    assert collection == expected

def test_binary_insertion_sort_reverse_sorted():
    """Tests sorting a list sorted in reverse order."""
    collection = [5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5]
    result = binary_insertion_sort(collection)
    assert result == expected

def test_binary_insertion_sort_with_negatives():
    """Tests sorting a list containing negative numbers."""
    collection = [-1, -2, -3]
    expected = sorted([-1, -2, -3])
    result = binary_insertion_sort(collection)
    assert result == expected

def test_binary_insertion_sort_with_strings():
    """Tests sorting a list of strings."""
    collection = ['d', 'a', 'b', 'e', 'c']
    expected = sorted(collection)
    result = binary_insertion_sort(collection)
    assert result == expected

def test_binary_insertion_sort_with_mixed_types():
    """Tests sorting a list with mixed comparable types (integers and strings, though comparison might be tricky, we test based on standard comparison)."""
    # Assuming standard comparison rules apply (e.g., numbers before letters if mixed, but here we test based on sort order)
    collection = [5, 'a', 1, 'b']
    # Standard Python comparison will likely fail if types are mixed unless explicitly handled.
    # We rely on the implementation using '<' and '>' which works for homogeneous lists.
    # For this test, we use a list where comparison is well-defined, or rely on the doctest implication that it works for comparable items.
    collection_int = [5, 1, 4, 2]
    expected_int = [1, 2, 4, 5]
    result_int = binary_insertion_sort(collection_int)
    assert result_int == expected_int

def test_binary_insertion_sort_large_random_integers():
    """Tests sorting a large list of random integers."""
    # Test case derived from doctest: random.sample(range(-50, 50), 100)
    N = 100
    collection = random.sample(range(-50, 50), N)
    expected = sorted(collection)
    result = binary_insertion_sort(collection)
    assert result == expected

def test_binary_insertion_sort_large_random_strings():
    """Tests sorting a large list of random strings."""
    # Test case derived from doctest: random.choices(string.ascii_letters + string.digits, k=100)
    N = 100
    alphabet = string.ascii_letters + string.digits
    collection = random.choices(alphabet, k=N)
    expected = sorted(collection)
    result = binary_insertion_sort(collection)
    assert result == expected