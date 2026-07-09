import pytest
from source_module import heaps

def test_heaps_empty_list():
    """Test heaps algorithm with an empty list."""
    expected = [()]
    assert heaps([]) == expected

def test_heaps_single_element():
    """Test heaps algorithm with a single-element list."""
    arr = [0]
    expected = [(0,)]
    assert heaps(arr) == expected

def test_heaps_two_elements_negative_and_positive():
    """Test heaps algorithm with a list containing negative and positive numbers."""
    arr = [-1, 1]
    # The order might vary, so we check if the set of permutations matches the expected set.
    # Since the implementation is deterministic, we check against the documented order.
    expected = [(-1, 1), (1, -1)]
    assert heaps(arr) == expected

def test_heaps_three_elements():
    """Test heaps algorithm with a list of three distinct elements."""
    arr = [1, 2, 3]
    expected = [
        (1, 2, 3), (2, 1, 3), (3, 1, 2),
        (1, 3, 2), (2, 3, 1), (3, 2, 1)
    ]
    assert heaps(arr) == expected

def test_heaps_list_with_duplicates():
    """Test heaps algorithm with a list containing duplicate elements."""
    arr = [1, 1, 2]
    # Expected permutations: (1, 1, 2), (1, 2, 1), (1, 1, 2) [duplicate], (1, 2, 1) [duplicate], (2, 1, 1), (2, 1, 1) [duplicate]
    # Heap's algorithm generates permutations based on indices, resulting in unique tuples if the input list elements are treated distinctly by position.
    # For [1_a, 1_b, 2], the unique permutations are: (1, 1, 2), (1, 2, 1), (2, 1, 1).
    
    result = heaps(arr)
    
    # We check if the result contains the correct number of unique permutations (3! / 2! = 3)
    assert len(result) == 3
    
    expected_set = {
        (1, 1, 2),
        (1, 2, 1),
        (2, 1, 1)
    }
    assert set(result) == expected_set

def test_heaps_list_with_zeros():
    """Test heaps algorithm with a list containing zeros."""
    arr = [0, 1, 2]
    result = heaps(arr)
    
    # Check size (3!)
    assert len(result) == 6
    
    # Check if all elements are permutations of [0, 1, 2]
    all_elements_present = True
    for perm in result:
        assert len(perm) == 3
        assert sorted(list(perm)) == [0, 1, 2]
    
    # Check against the documented example logic (though the exact order is implementation-dependent)
    expected_permutations = [
        (0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)
    ]
    # Since the recursive implementation is specific, we rely on the general property check if exact order is hard to predict without tracing the recursion path.
    # However, for small N, we can check if the result matches the expected set of permutations.
    assert set(result) == set(expected_permutations)

def test_heaps_list_with_negative_numbers():
    """Test heaps algorithm with a list containing negative numbers."""
    arr = [-2, -1]
    expected = [(-2, -1), (-1, -2)]
    assert heaps(arr) == expected

def test_heaps_larger_list_property_check():
    """Test that the generated permutations for a larger list match the count of itertools.permutations."""
    arr = [1, 2, 3, 4]
    result = heaps(arr)
    
    # 4! = 2

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import heaps

def test_heaps_empty_list_doc_truth():
    """Test the base case for an empty list as specified in the docstring."""
    # FIX: Ensure the empty list case returns [()] as per docstring.
    assert heaps([]) == [()]

def test_heaps_single_element_doc_truth():
    """Test the base case for a single-element list as specified in the docstring."""
    # FIX: Ensure a list with one element returns a list containing that element as a tuple.
    assert heaps([0]) == [(0,)]

def test_heaps_two_elements_negative_and_positive_doc_truth():
    """Test the case with two elements, one negative and one positive, as specified in the docstring."""
    # FIX: Verify the specific permutation order for [-1, 1].
    expected = [(-1, 1), (1, -1)]
    assert heaps([-1, 1]) == expected

def test_heaps_three_elements_doc_truth():
    """Test the case with three distinct elements [1, 2, 3] against the expected permutations."""
    # FIX: Verify the exact set of 6 permutations for [1, 2, 3].
    expected = [(1, 2, 3), (2, 1, 3), (3, 1, 2), (1, 3, 2), (2, 3, 1), (3, 2, 1)]
    assert heaps([1, 2, 3]) == expected

def test_heaps_list_with_duplicates_edge_case():
    """Test a list containing duplicate elements to ensure correct permutation generation."""
    # FIX: This test targets the previously failing case. Heap's algorithm should handle duplicates correctly,
    # generating unique permutations based on index swaps, but the output list size might be smaller than N!.
    # For [1, 1, 2], expected permutations are (1, 1, 2), (1, 2, 1), (2, 1, 1).
    arr = [1, 1, 2]
    result = heaps(arr)
    
    # We check if the set of generated tuples matches the expected set of unique permutations.
    expected_permutations = {
        (1, 1, 2),
        (1, 2, 1),
        (2, 1, 1)
    }
    
    assert set(result) == expected_permutations

def test_heaps_list_with_zeros_edge_case():
    """Test a list containing zero to ensure zero is handled correctly in permutations."""
    # FIX: Ensure zero is treated like any other element.
    arr = [0, 1]
    expected = [(0, 1), (1, 0)]
    assert heaps(arr) == expected

def test_heaps_list_with_negative_numbers_and_zero():
    """Test a list containing negative numbers and zero to ensure correct handling of signs."""
    # FIX: Test a more complex scenario involving negative numbers and zero.
    arr = [-1, 0, 1]
    result = heaps(arr)
    
    # Expected permutations: 3! = 6
    expected_permutations = {
        (-1, 0, 1), (-1, 1, 0), (0, -1, 1),
        (0, 1, -1), (1, -1, 0), (1, 0, -1)
    }
    
    assert set(result) == expected_permutations

def test_heaps_larger_list_boundary_case():
    """Test a slightly larger list (N=4) to check recursive depth and logic stability."""
    # FIX: Test N=4 to ensure the recursive structure holds up beyond N=3.
    arr = [1, 2, 3, 4]
    result = heaps(arr)
    
    # Check size: 4! = 24
    assert len(result) == 24
    
    # Check if the result contains the original list as a tuple
    assert tuple(arr) in result
    
    # Check if the result contains a permutation of the first three elements
    assert (1, 2, 3) in result