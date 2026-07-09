import collections
import pytest
from source_module import first_is_consecutive, second_is_consecutive

def test_first_is_consecutive_consecutive_sequence():
    """Test first_is_consecutive with a stack containing a consecutive sequence starting from the bottom."""
    # Example from docstring: bottom [3, 4, 5, 6, 7] top
    stack = [3, 4, 5, 6, 7]
    assert first_is_consecutive(stack) is True

def test_first_is_consecutive_consecutive_sequence_odd_length():
    """Test first_is_consecutive with an odd number of elements forming a consecutive sequence."""
    # Stack: [1, 2, 3] (bottom to top)
    stack = [1, 2, 3]
    assert first_is_consecutive(stack) is True

def test_first_is_consecutive_not_consecutive():
    """Test first_is_consecutive when the sequence is not consecutive."""
    # Example from docstring: bottom [3, 4, 6, 7] top
    stack = [3, 4, 6, 7]
    assert first_is_consecutive(stack) is False

def test_first_is_consecutive_reverse_order():
    """Test first_is_consecutive when the sequence is in reverse order (should fail based on logic)."""
    # Example from docstring: bottom [3, 2, 1] top
    stack = [3, 2, 1]
    # The logic pops 1, then 2. 1 - 2 != 1, so it should return False immediately.
    assert first_is_consecutive(stack) is False

def test_first_is_consecutive_single_element():
    """Test first_is_consecutive with a single element stack."""
    stack = [5]
    # len(stack) == 0 after first pop, returns True
    assert first_is_consecutive(stack) is True

def test_first_is_consecutive_empty_stack():
    """Test first_is_consecutive with an empty stack."""
    stack = []
    # Loop range(0) does not run, returns True at the end
    assert first_is_consecutive(stack) is True

def test_first_is_consecutive_non_consecutive_start():
    """Test first_is_consecutive where the sequence starts but is broken later."""
    # Stack: [1, 2, 4] (bottom to top)
    stack = [1, 2, 4]
    # Pop 4, pop 2. 4 - 2 != 1. Should return False.
    assert first_is_consecutive(stack) is False

def test_first_is_consecutive_complex_consecutive():
    """Test first_is_consecutive with a longer consecutive sequence."""
    # Stack: [10, 11, 12, 13]
    stack = [10, 11, 12, 13]
    assert first_is_consecutive(stack) is True

def test_second_is_consecutive_consecutive_sequence():
    """Test second_is_consecutive with a stack containing a consecutive sequence starting from the bottom."""
    # Example: [3, 4, 5, 6, 7]
    stack = [3, 4, 5, 6, 7]
    assert second_is_consecutive(stack) is True

def test_second_is_consecutive_consecutive_sequence_odd_length():
    """Test second_is_consecutive with an odd number of elements forming a consecutive sequence."""
    # Stack: [1, 2, 3]
    stack = [1, 2, 3]
    assert second_is_consecutive(stack) is True

def test_second_is_consecutive_not_consecutive():
    """Test second_is_consecutive when the sequence is not consecutive."""
    # Example: [3, 4, 6, 7]
    stack = [3, 4, 6, 7]
    # Pop 7, pop 6. 7 - 6 = 1. OK. Stack becomes [3, 4].
    # Pop 4, pop 3. 4 - 3 = 1.

# --- New tests from Iteration 2 ---
import collections
import pytest
from unittest.mock import MagicMock
from source_module import first_is_consecutive, second_is_consecutive

def test_first_is_consecutive_empty_stack():
    """Test case for an empty stack input."""
    # FIX: Ensure the empty stack case is explicitly tested, which seems covered but good to verify logic flow.
    stack = []
    assert first_is_consecutive(stack) is True

def test_first_is_consecutive_single_element():
    """Test case for a stack with a single element."""
    # FIX: Test the single element case which should return True based on the logic flow (len(stack) == 0 check).
    stack = [5]
    assert first_is_consecutive(stack) is True

def test_first_is_consecutive_consecutive_sequence():
    """Test case for a stack containing a consecutive sequence starting from the bottom."""
    # FIX: Test a standard consecutive sequence [3, 4, 5, 6, 7] as described in the docstring example.
    stack = [3, 4, 5, 6, 7]
    assert first_is_consecutive(stack) is True

def test_first_is_consecutive_not_consecutive():
    """Test case for a stack that is not consecutive."""
    # FIX: Test a stack like [3, 4, 6, 7] as described in the docstring example.
    stack = [3, 4, 6, 7]
    assert first_is_consecutive(stack) is False

def test_first_is_consecutive_reverse_order():
    """Test case for a stack with reverse order [3, 2, 1], which should return False."""
    # FIX: Test the reverse order case mentioned in the docstring.
    stack = [3, 2, 1]
    assert first_is_consecutive(stack) is False

def test_first_is_consecutive_non_consecutive_start():
    """Test case for a stack where the sequence is not consecutive from the bottom."""
    # FIX: Test a case where the first two popped elements are not consecutive.
    stack = [1, 3, 4]
    assert first_is_consecutive(stack) is False

def test_first_is_consecutive_odd_length_stack_consecutive():
    """Test case for an odd length stack that is consecutive."""
    # FIX: Test an odd length stack that is consecutive, e.g., [3, 4, 5].
    stack = [3, 4, 5]
    assert first_is_consecutive(stack) is True

def test_first_is_consecutive_odd_length_stack_not_consecutive():
    """Test case for an odd length stack that is not consecutive."""
    # FIX: Test an odd length stack that is not consecutive, e.g., [3, 4, 6].
    stack = [3, 4, 6]
    assert first_is_consecutive(stack) is False

def test_first_is_consecutive_boundary_case_just_misses():
    """Test case for a stack that is almost consecutive but misses one number."""
    # FIX: Test a case that fails near the end, e.g., [3, 4, 6].
    stack = [3, 4, 6]
    assert first_is_consecutive(stack) is False

def test_second_is_consecutive_empty_stack():
    """Test case for an empty stack input for second_is_consecutive."""
    # FIX: Test the empty stack case for second_is_consecutive.
    stack = []
    assert second_is_consecutive(stack) is True

def test_second_is_consecutive_single_element():
    """Test case for a stack with a single element for second_is_consecutive."""
    # FIX: Test the single element case for second_is_consecutive.
    stack = [5]
    assert second_is_consecutive(stack) is True

def test_second_is_consecutive_consecutive_sequence():
    """Test case for a stack containing a consecutive sequence starting from the bottom for second_is_consecutive."""
    # FIX: Test a standard consecutive sequence [3, 4, 5, 6, 7].