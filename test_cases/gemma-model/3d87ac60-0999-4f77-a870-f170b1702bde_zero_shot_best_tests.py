import pytest
from source_module import jaccard_similarity

def test_jaccard_similarity_sets_normal_case():
    """Tests jaccard_similarity with two sets, matching doctest example."""
    set_a = {'a', 'b', 'c', 'd', 'e'}
    set_b = {'c', 'd', 'e', 'f', 'h', 'i'}
    expected = 0.375
    assert jaccard_similarity(set_a, set_b) == expected

def test_jaccard_similarity_sets_identical():
    """Tests jaccard_similarity when set_a and set_b are identical sets."""
    set_a = {'a', 'b', 'c', 'd', 'e'}
    expected = 1.0
    assert jaccard_similarity(set_a, set_a) == expected

def test_jaccard_similarity_sets_identical_alternative_union():
    """Tests jaccard_similarity when set_a and set_b are identical sets with alternative_union=True."""
    set_a = {'a', 'b', 'c', 'd', 'e'}
    # Expected based on doctest: 0.5 (len(A) + len(B)) / (len(A) + len(B)) = 1.0 / 2.0 = 0.5
    expected = 0.5
    assert jaccard_similarity(set_a, set_a, True) == expected

def test_jaccard_similarity_lists_and_tuples_normal_case():
    """Tests jaccard_similarity with list and tuple inputs, matching doctest example."""
    set_a = ['a', 'b', 'c', 'd', 'e']
    set_b = ('c', 'd', 'e', 'f', 'h', 'i')
    expected = 0.375
    assert jaccard_similarity(set_a, set_b) == expected

def test_jaccard_similarity_lists_and_tuples_order_independent():
    """Tests jaccard_similarity when inputs are lists and tuples, order should not matter."""
    set_a = ('c', 'd', 'e', 'f', 'h', 'i')
    set_b = ['a', 'b', 'c', 'd', 'e']
    expected = 0.375
    assert jaccard_similarity(set_a, set_b) == expected

def test_jaccard_similarity_lists_and_tuples_alternative_union_case():
    """Tests jaccard_similarity with list and tuple inputs and alternative_union=True, matching doctest example."""
    set_a = ('c', 'd', 'e', 'f', 'h', 'i')  # len = 6
    set_b = ['a', 'b', 'c', 'd']          # len = 4
    # Intersection: {'c', 'd'} -> length 2
    # Alternative Union: len(A) + len(B) = 6 + 4 = 10
    # Expected: 2 / 10 = 0.2
    expected = 0.2
    assert jaccard_similarity(set_a, set_b, True) == expected

def test_jaccard_similarity_sets_and_list_mixed_types():
    """Tests jaccard_similarity when one input is a set and the other is a list."""
    set_a = {'a', 'b'}
    set_b = ['c', 'd']
    # Intersection: 0
    # Union (standard): {'a', 'b', 'c', 'd'} -> length 4
    # Expected: 0 / 4 = 0.0
    expected = 0.0
    assert jaccard_similarity(set_a, set_b) == expected

def test_jaccard_similarity_sets_and_list_alternative_union():
    """Tests jaccard_similarity when one input is a set and the other is a list with alternative_union=True."""
    set_a = {'a', 'b'}  # len 2
    set_b = ['c', 'd']  # len 2
    # Intersection: 0
    # Alternative Union: len(A) + len(B) = 2 + 2 = 4
    # Expected:

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import jaccard_similarity

def test_jaccard_similarity_sets_normal_case():
    """Test the standard Jaccard similarity calculation when both inputs are sets."""
    # FIX: This test is likely passing, but we verify the documented example.
    set_a = {'a', 'b', 'c', 'd', 'e'}
    set_b = {'c', 'd', 'e', 'f', 'h', 'i'}
    assert jaccard_similarity(set_a, set_b) == 0.375

def test_jaccard_similarity_sets_identical():
    """Test Jaccard similarity when set_a and set_b are identical sets."""
    # FIX: This test is likely passing, verifying the documented example.
    set_a = {'a', 'b', 'c', 'd', 'e'}
    assert jaccard_similarity(set_a, set_a) == 1.0

def test_jaccard_similarity_sets_identical_alternative_union():
    """Test Jaccard similarity when sets are identical and alternative_union is True."""
    # FIX: This test is likely passing, verifying the documented example.
    set_a = {'a', 'b', 'c', 'd', 'e'}
    assert jaccard_similarity(set_a, set_a, True) == 0.5

def test_jaccard_similarity_lists_and_tuples_normal_case():
    """Test Jaccard similarity when set_a is a list and set_b is a tuple."""
    # FIX: This test is likely passing, verifying the documented example.
    set_a = ['a', 'b', 'c', 'd', 'e']
    set_b = ('c', 'd', 'e', 'f', 'h', 'i')
    assert jaccard_similarity(set_a, set_b) == 0.375

def test_jaccard_similarity_tuples_and_lists_order_independent():
    """Test Jaccard similarity when set_a is a tuple and set_b is a list (order independent check)."""
    # FIX: This test is likely passing, verifying the documented example.
    set_a = ('c', 'd', 'e', 'f', 'h', 'i')
    set_b = ['a', 'b', 'c', 'd', 'e']
    assert jaccard_similarity(set_a, set_b) == 0.375

def test_jaccard_similarity_tuples_and_lists_alternative_union_case():
    """Test Jaccard similarity when set_a is a tuple and set_b is a list with alternative_union=True."""
    # FIX: This test is likely passing, verifying the documented example.
    set_a = ('c', 'd', 'e', 'f', 'h', 'i')
    set_b = ['a', 'b', 'c', 'd']
    assert jaccard_similarity(set_a, set_b, True) == 0.2

def test_jaccard_similarity_sets_and_list_mixed_types_failure():
    """
    Test the specific ValueError raised when mixing set and list/tuple types,
    as indicated by the failing test in the previous run.
    """
    # FIX: This test specifically targets the documented ValueError condition.
    set_a = {'a', 'b'}
    list_b = ['c', 'd']
    with pytest.raises(ValueError, match="Set a and b must either both be sets or be either a list or a tuple."):
        jaccard_similarity(set_a, list_b)

def test_jaccard_similarity_list_and_list_alternative_union():
    """Test Jaccard similarity when both inputs are lists and alternative_union is True."""
    # FIX: New test case to ensure list/list handling with alternative_union works correctly.
    list_a = ['x', 'y']
    list_b = ['y', 'z']
    # Intersection: {'y'} (length 1)
    # Alternative Union: len(list_a) + len(list_b) = 2 + 2 = 4
    # Expected: 1 / 4 = 0.25