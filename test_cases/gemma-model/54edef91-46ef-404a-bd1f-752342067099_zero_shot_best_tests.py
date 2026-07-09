import pytest
from source_module import three_sum

def test_three_sum_example_case():
    """
    Tests the provided example case: S = [-1, 0, 1, 2, -1, -4].
    Expected triplets: (-1, 0, 1) and (-1, -1, 2).
    """
    array = [-1, 0, 1, 2, -1, -4]
    expected = {
        (-1, 0, 1),
        (-1, -1, 2)
    }
    result = three_sum(array)
    assert result == expected

def test_three_sum_no_triplets():
    """
    Tests an array where no three elements sum to zero.
    """
    array = [1, 2, 3, 4, 5]
    expected = set()
    result = three_sum(array)
    assert result == expected

def test_three_sum_with_zero():
    """
    Tests an array containing zero, ensuring triplets involving zero are found.
    """
    array = [-1, 0, 1, 2, -1, -4]
    # This case is covered by the example, but testing a simpler zero case.
    array_simple = [-2, 0, 2, 1, -1]
    expected = {(-2, 0, 2), (-2, 1, 1)} # Wait, the logic handles duplicates in the input array.
    # Let's trace [-2, 0, 2, 1, -1] sorted: [-2, -1, 0, 1, 2]
    # i=0, array[i]=-2. l=1, r=4.
    # l=1, r=4: -2 + (-1) + 2 = -1 (< 0) -> l=2
    # l=2, r=4: -2 + 0 + 2 = 0 (Found: (-2, 0, 2)). l=3, r=3. Loop ends.
    # i=1, array[i]=-1. l=2, r=4.
    # l=2, r=4: -1 + 0 + 2 = 1 (> 0) -> r=3
    # l=2, r=3: -1 + 0 + 1 = 0 (Found: (-1, 0, 1)). l=3, r=2. Loop ends.
    # i=2, array[i]=0. l=3, r=4.
    # l=3, r=4: 0 + 1 + 2 = 3 (> 0) -> r=3. Loop ends.
    
    expected_simple = {(-2, 0, 2), (-1, 0, 1)}
    result = three_sum(array_simple)
    assert result == expected_simple

def test_three_sum_all_same_elements():
    """
    Tests an array where all elements are the same (no solution possible unless the element is 0).
    """
    array = [5, 5, 5, 5]
    expected = set()
    result = three_sum(array)
    assert result == expected

def test_three_sum_with_duplicates_and_zero():
    """
    Tests an array with multiple duplicates and zeros to ensure duplicate triplet removal works correctly.
    """
    array = [-2, 0, 0, 2, 2]
    # Sorted: [-2, 0, 0, 2, 2]
    # i=0, array[i]=-2. l=1, r=4.
    # l=1, r=4: -2 + 0 + 2 = 0 (Found: (-2, 0, 2)). l=2, r=3.
    # l=2, r=3: -2 + 0 + 2 = 0 (Found: (-2, 0, 2)). l=3, r=2. Loop ends.
    # i=1, array[i]=0. Skip because array[1] == array[0] is false, but we check i>0 and array[i] == array[i-1]
    # i=1, array[i]=0. array[1] != array[0]. l=

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import three_sum

def test_three_sum_example_case():
    """
    Test case based on the docstring example: S = [-1, 0, 1, 2, -1, -4]
    Expected triplets: (-1, 0, 1) and (-1, -1, 2).
    The function returns a set of sorted tuples implicitly by the logic,
    but the stored tuple order depends on the iteration. We check for the presence
    of the expected unique triplets.
    """
    array = [-1, 0, 1, 2, -1, -4]
    result = three_sum(array)
    
    expected = {
        (-1, 0, 1),
        (-1, -1, 2)
    }
    assert result == expected

def test_three_sum_no_triplets():
    """
    Test case where no combination sums to zero.
    """
    array = [1, 2, 3, 4, 5]
    result = three_sum(array)
    assert result == set()

def test_three_sum_with_zero():
    """
    Test case specifically checking behavior when zero is present and forms a triplet.
    """
    array = [-1, 0, 1, 2]
    result = three_sum(array)
    expected = {(-1, 0, 1)}
    assert result == expected

def test_three_sum_all_same_elements():
    """
    Test case where all elements are the same (e.g., [2, 2, 2, 2]).
    Should return an empty set as distinct elements a, b, c are required,
    and the logic skips duplicates effectively.
    """
    array = [2, 2, 2, 2]
    result = three_sum(array)
    assert result == set()

def test_three_sum_with_duplicates_and_zero():
    """
    Test case covering duplicates and zero, ensuring duplicate triplets are removed.
    Example: [-1, -1, 0, 1, 1] -> (-1, 0, 1) and (-1, -1, 2) if 2 was present.
    Using [-1, -1, 0, 1, 1] -> only (-1, 0, 1) is possible.
    """
    array = [-1, -1, 0, 1, 1]
    result = three_sum(array)
    expected = {(-1, 0, 1)}
    assert result == expected

def test_three_sum_boundary_case_negative_only():
    """
    Test case focusing on the boundary condition where all numbers are negative.
    Example: [-5, -3, -2, 1, 2, 3] (If we only use negatives: [-5, -3, -2, -1])
    """
    array = [-5, -3, -2, -1]
    result = three_sum(array)
    assert result == set()

def test_three_sum_edge_case_small_array():
    """
    Test case for a very small array where a triplet might exist or not.
    """
    array = [-1, 0, 1]
    result = three_sum(array)
    expected = {( -1, 0, 1 )}
    assert result == expected

def test_three_sum_uncovered_path_l_advances_past_r_boundary():
    """
    FIX: This test targets line 44 (l += 1; r -= 1) after finding a triplet,
    ensuring the pointers correctly move past the found elements to search for new ones.
    We construct an array that forces the 'else' block execution and subsequent pointer movement.
    """
    # Array designed to hit the 'else' block early and test the duplicate removal logic
    # Array: [-2, -1, 0, 0, 1, 2] -> Sorted: [-2, -1, 0, 0, 1, 2]
    # i=0, array[i]=-2. l=1, r=5.
    # l=1, r=5: s = -2 + (-1) + 2 = -1 (s < 0) -> l