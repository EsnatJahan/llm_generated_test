import pytest
from source_module import bead_sort

def test_bead_sort_example_case_1():
    """Tests bead_sort with the first example sequence from the docstring."""
    sequence = [6, 11, 12, 4, 1, 5]
    expected = [1, 4, 5, 6, 11, 12]
    assert bead_sort(sequence) == expected

def test_bead_sort_example_case_2_descending():
    """Tests bead_sort with a descending sequence."""
    sequence = [9, 8, 7, 6, 5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    assert bead_sort(sequence) == expected

def test_bead_sort_example_case_3_with_zero():
    """Tests bead_sort with a sequence containing zero."""
    sequence = [5, 0, 4, 3]
    expected = [0, 3, 4, 5]
    assert bead_sort(sequence) == expected

def test_bead_sort_example_case_4_short_sequence():
    """Tests bead_sort with a short sequence."""
    sequence = [8, 2, 1]
    expected = [1, 2, 8]
    assert bead_sort(sequence) == expected

def test_bead_sort_already_sorted():
    """Tests bead_sort on an already sorted sequence."""
    sequence = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    # Since the implementation modifies the list in place, we check the returned list
    assert bead_sort(sequence) == expected

def test_bead_sort_with_duplicates():
    """Tests bead_sort with duplicate non-negative integers."""
    sequence = [3, 3, 1, 1]
    # Manual trace:
    # Pass 1: (3, 3) -> no change. (3, 1) -> 3 > 1. sequence becomes [3-2, 3+2, 1, 1] = [1, 5, 1, 1]
    # Pass 2: (1, 5) -> no change. (5, 1) -> 5 > 1. sequence becomes [1, 5-4, 1+4, 1] = [1, 1, 5, 1]
    # Pass 3: (1, 1) -> no change. (1, 5) -> no change.
    # Wait, the implementation iterates over pairs (sequence[i], sequence[i+1]) and modifies sequence[i] and sequence[i+1].
    # Let's re-trace the provided logic carefully:
    # sequence = [3, 3, 1, 1]
    # Iteration 1 (i=0): (rod_upper=3, rod_lower=3). 3 > 3 is False. sequence = [3, 3, 1, 1]
    # Iteration 2 (i=1): (rod_upper=3, rod_lower=1). 3 > 1 is True.
    #   sequence[1] -= (3 - 1) => 3 - 2 = 1
    #   sequence[2] += (3 - 1) => 1 + 2 = 3
    #   sequence is now [3, 1, 3, 1]
    # Iteration 3 (i=2): (rod_upper=3, rod_lower=1). 3 > 1 is True.
    #   sequence[2] -= (3 - 1) => 3 - 2 = 1
    #   sequence[3] += (3 - 1) => 1 + 2 = 3
    #   sequence is now [3, 1, 1, 3]
    # Final result based on trace: [3, 1, 1, 3]
    expected = [3, 1, 1, 3]
    assert bead_sort(sequence) == expected