import pytest
from source_module import jaccard_similarity

def test_jaccard_similarity_sets_normal_case():
    """Tests jaccard_similarity with two sets, expecting 0.375 based on documentation."""
    set_a = {'a', 'b', 'c', 'd', 'e'}
    set_b = {'c', 'd', 'e', 'f', 'h', 'i'}
    assert jaccard_similarity(set_a, set_b) == 0.375

def test_jaccard_similarity_sets_identical():
    """Tests jaccard_similarity when set_a and set_b are identical sets, expecting 1.0."""
    set_a = {'a', 'b', 'c', 'd', 'e'}
    assert jaccard_similarity(set_a, set_a) == 1.0

def test_jaccard_similarity_sets_identical_alternative_union():
    """Tests jaccard_similarity when set_a and set_b are identical sets with alternative_union=True, expecting 0.5."""
    set_a = {'a', 'b', 'c', 'd', 'e'}
    assert jaccard_similarity(set_a, set_a, True) == 0.5

def test_jaccard_similarity_lists_and_tuples_normal_case():
    """Tests jaccard_similarity with list and tuple inputs, expecting 0.375."""
    set_a = ['a', 'b', 'c', 'd', 'e']
    set_b = ('c', 'd', 'e', 'f', 'h', 'i')
    assert jaccard_similarity(set_a, set_b) == 0.375

def test_jaccard_similarity_tuples_and_lists_order_independent():
    """Tests jaccard_similarity when input types are mixed (tuple and list), expecting 0.375."""
    set_a = ('c', 'd', 'e', 'f', 'h', 'i')
    set_b = ['a', 'b', 'c', 'd', 'e']
    assert jaccard_similarity(set_a, set_b) == 0.375

def test_jaccard_similarity_lists_and_tuples_alternative_union_case():
    """Tests jaccard_similarity with list and tuple inputs and alternative_union=True, expecting 0.2."""
    set_a = ('c', 'd', 'e', 'f', 'h', 'i')
    set_b = ['a', 'b', 'c', 'd']
    # Intersection: {'c', 'd'} -> length 2
    # Alternative Union: len(set_a) + len(set_b) = 6 + 4 = 10
    # Expected: 2 / 10 = 0.2
    assert jaccard_similarity(set_a, set_b, True) == 0.2

def test_jaccard_similarity_sets_and_list_mixed_types():
    """Tests jaccard_similarity with a set and a list input."""
    set_a = {'a', 'b'}
    set_b = ['c', 'd']
    # Intersection: 0
    # Union (standard): {'a', 'b', 'c', 'd'} -> length 4. Result: 0/4 = 0.0
    assert jaccard_similarity(set_a, set_b) == 0.0

def test_jaccard_similarity_list_and_list_no_intersection():
    """Tests jaccard_similarity with two lists with no common elements."""
    list_a = [1, 2, 3]
    list_b = [4, 5, 6]
    # Intersection: 0
    # Union (standard): [1, 2, 3, 4, 5, 6] -> length 6. Result: 0/6 = 0.0
    assert jaccard_similarity(list_a, list_b) == 0.0

def test_jaccard_similarity_list_and_list_with_intersection():
    """Tests jaccard_similarity with two lists that share elements."""
    list_a = [1, 2, 3]
    list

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
    """Test Jaccard similarity when both sets are identical (should be 1.0)."""
    # FIX: Verifying the documented case for identical sets.
    set_a = {'a', 'b', 'c', 'd', 'e'}
    assert jaccard_similarity(set_a, set_a) == 1.0

def test_jaccard_similarity_sets_identical_alternative_union():
    """Test Jaccard similarity when both sets are identical with alternative_union=True (should be 0.5)."""
    # FIX: Verifying the documented case for identical sets with alternative_union=True.
    set_a = {'a', 'b', 'c', 'd', 'e'}
    assert jaccard_similarity(set_a, set_a, True) == 0.5

def test_jaccard_similarity_lists_and_tuples_normal_case():
    """Test Jaccard similarity when inputs are lists and tuples, checking order independence."""
    # FIX: Verifying the documented case where list and tuple are mixed types.
    set_a = ['a', 'b', 'c', 'd', 'e']
    set_b = ('c', 'd', 'e', 'f', 'h', 'i')
    assert jaccard_similarity(set_a, set_b) == 0.375

def test_jaccard_similarity_tuples_and_lists_order_independent():
    """Test Jaccard similarity when inputs are tuples and lists, ensuring order doesn't matter."""
    # FIX: Verifying the documented case where tuple and list are swapped.
    set_a = ('c', 'd', 'e', 'f', 'h', 'i')
    set_b = ['a', 'b', 'c', 'd', 'e']
    assert jaccard_similarity(set_a, set_b) == 0.375

def test_jaccard_similarity_tuples_and_lists_alternative_union_case():
    """Test Jaccard similarity when inputs are tuple and list with alternative_union=True."""
    # FIX: Verifying the documented case for tuple and list with alternative_union=True.
    set_a = ('c', 'd', 'e', 'f', 'h', 'i')
    set_b = ['a', 'b', 'c', 'd']
    assert jaccard_similarity(set_a, set_b, True) == 0.2

def test_jaccard_similarity_sets_and_list_mixed_types():
    """
    Test the failing case identified in the previous run: set vs list input.
    The function logic should handle this by raising ValueError if types are mixed
    and not both set/set or both list/tuple.
    """
    # FIX: This test targets the ValueError raised when types are mixed (set and list).
    set_a = {'a', 'b'}
    set_b = ['c', 'd']
    with pytest.raises(ValueError, match="Set a and b must either both be sets or be either a list or a tuple."):
        jaccard_similarity(set_a, set_b)

def test_jaccard_similarity_list_and_tuple_alternative_union():
    """Test Jaccard similarity for list and tuple inputs with alternative_union=True."""
    # FIX: Testing the list/tuple branch with alternative_union=True.
    set_a = ['x', 'y']
    set_b = ('y', 'z')
    # Intersection: {'y'} -> length 1
    # Alternative Union: len(set_a) + len(set_b) = 2 + 2 = 4
    # Expected: 1 /