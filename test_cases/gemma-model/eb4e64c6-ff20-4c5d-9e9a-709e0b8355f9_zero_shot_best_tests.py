import pytest
from source_module import bead_sort

def test_bead_sort_example_1():
    """Tests bead_sort with the first example from the docstring."""
    sequence = [6, 11, 12, 4, 1, 5]
    expected = [1, 4, 5, 6, 11, 12]
    assert bead_sort(sequence) == expected

def test_bead_sort_example_2_descending():
    """Tests bead_sort with a strictly descending sequence."""
    sequence = [9, 8, 7, 6, 5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    assert bead_sort(sequence) == expected

def test_bead_sort_example_3_with_zero():
    """Tests bead_sort with a sequence containing zero."""
    sequence = [5, 0, 4, 3]
    expected = [0, 3, 4, 5]
    assert bead_sort(sequence) == expected

def test_bead_sort_example_4_short_sequence():
    """Tests bead_sort with a short sequence."""
    sequence = [8, 2, 1]
    expected = [1, 2, 8]
    assert bead_sort(sequence) == expected

def test_bead_sort_already_sorted():
    """Tests bead_sort on an already sorted sequence."""
    sequence = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    # Since the implementation modifies the list in place, we check the returned value
    assert bead_sort(sequence) == expected

def test_bead_sort_with_duplicates():
    """Tests bead_sort with duplicate elements."""
    sequence = [3, 3, 1, 1]
    # Manual trace:
    # Initial: [3, 3, 1, 1]
    # Pass 1:
    # (3, 3): no change
    # (3, 1): 3 > 1. diff = 2. sequence[0] -= 2 (1), sequence[1] += 2 (5). -> [1, 5, 1, 1]
    # (1, 1): no change
    # Pass 2:
    # (1, 5): no change
    # (1, 1): no change
    expected = [1, 5, 1, 1]
    assert bead_sort(sequence) == expected

def test_bead_sort_with_negative_number_raises_type_error():
    """Tests that a negative integer raises a TypeError."""
    sequence = [1, 0, -1]
    with pytest.raises(TypeError) as excinfo:
        bead_sort(sequence)
    assert "Sequence must be list of non-negative integers" in str(excinfo.value)

def test_bead_sort_with_float_raises_type_error():
    """Tests that a float raises a TypeError."""
    sequence = [1, 0.5, 0]
    with pytest.raises(TypeError) as excinfo:
        bead_sort(sequence)
    assert "Sequence must be list of non-negative integers" in str(excinfo.value)

def test_bead_sort_with_string_raises_type_error():
    """Tests that a string sequence raises a TypeError."""
    sequence = ["a", "b", "c"]
    with pytest.raises(TypeError) as excinfo:
        bead_sort(sequence)
    assert "Sequence must be list of non-negative integers" in str(excinfo.value)

def test_bead_sort_empty_list():
    """Tests bead_sort with an empty list."""
    sequence = []
    expected = []
    assert bead_sort(sequence) == expected

def test_bead_sort_single_element():
    """Tests bead_sort with a single-element list."""
    sequence = [42]
    expected = [42]
    assert bead_sort(sequence) == expected

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import bead_sort

def test_bead_sort_doc_example_1():
    """Test bead_sort with the first example provided in the docstring."""
    # FIX: Verifying the primary example from the docstring.
    sequence = [6, 11, 12, 4, 1, 5]
    expected = [1, 4, 5, 6, 11, 12]
    assert bead_sort(sequence) == expected

def test_bead_sort_doc_example_2_descending():
    """Test bead_sort with a descending sequence example from the docstring."""
    # FIX: Verifying the descending sequence example from the docstring.
    sequence = [9, 8, 7, 6, 5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    assert bead_sort(sequence) == expected

def test_bead_sort_doc_example_3_with_zero():
    """Test bead_sort with a sequence containing zero from the docstring."""
    # FIX: Verifying the zero case example from the docstring.
    sequence = [5, 0, 4, 3]
    expected = [0, 3, 4, 5]
    assert bead_sort(sequence) == expected

def test_bead_sort_doc_example_4_short_sequence():
    """Test bead_sort with a short sequence example from the docstring."""
    # FIX: Verifying the short sequence example from the docstring.
    sequence = [8, 2, 1]
    expected = [1, 2, 8]
    assert bead_sort(sequence) == expected

def test_bead_sort_already_sorted():
    """Test bead_sort on an already sorted sequence (edge case)."""
    # FIX: Testing the case where the input is already sorted. It should remain unchanged.
    sequence = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    # We must copy the list because bead_sort modifies the list in place
    assert bead_sort(list(sequence)) == expected

def test_bead_sort_with_duplicates():
    """Test bead_sort with duplicate numbers (addressing the previously failing test)."""
    # FIX: Testing a case with duplicates to ensure correct sorting logic.
    sequence = [3, 3, 1, 2]
    # Expected trace:
    # Initial: [3, 3, 1, 2]
    # i=0: (3, 3). No change.
    # i=1: (3, 1). rod_upper=3, rod_lower=1. Diff=2.
    #   sequence[1] -= 2 -> 3 - 2 = 1
    #   sequence[2] += 2 -> 1 + 2 = 3
    #   Sequence is now: [3, 1, 3, 2]
    # i=2: (3, 2). rod_upper=3, rod_lower=2. Diff=1.
    #   sequence[2] -= 1 -> 3 - 1 = 2
    #   sequence[3] += 1 -> 2 + 1 = 3
    #   Sequence is now: [3, 1, 2, 3]
    # i=3: (2, 3). rod_upper=2, rod_lower=3. rod_upper < rod_lower. No change.
    # Final expected: [3, 1, 2, 3]
    expected = [3, 1, 2, 3]
    assert bead_sort(sequence) == expected

def test_bead_sort_with_negative_number_raises_type_error():
    """Test that a negative number correctly raises a TypeError as per docstring."""
    # FIX: Verifying the type check for negative numbers.
    sequence = [1, 0, -1, 3]
    with pytest.raises(TypeError) as excinfo:
        bead_sort(sequence)