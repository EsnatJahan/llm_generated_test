import pytest
import collections
from source_module import first_stutter, second_stutter

def test_first_stutter_example_case():
    """Tests first_stutter with the example stack [3, 7, 1, 14, 9] (bottom to top)."""
    # The input stack is [3, 7, 1, 14, 9] (bottom is 3, top is 9)
    # stack.pop() retrieves 9, 14, 1, 7, 3 in that order.
    # storage_stack will be [9, 14, 1, 7, 3]
    # After first loop: storage_stack is popped: 3, 7, 1, 14, 9 (in order of pop)
    # stack.append(val), stack.append(val) for each popped value.
    # The final stack should be [3, 3, 7, 7, 1, 1, 14, 14, 9, 9] (bottom to top)
    initial_stack = [3, 7, 1, 14, 9]
    expected_stack = [3, 3, 7, 7, 1, 1, 14, 14, 9, 9]
    result = first_stutter(initial_stack)
    assert result == expected_stack

def test_first_stutter_single_element():
    """Tests first_stutter with a stack containing a single element."""
    initial_stack = [42]
    expected_stack = [42, 42]
    result = first_stutter(initial_stack)
    assert result == expected_stack

def test_first_stutter_empty_stack():
    """Tests first_stutter with an empty stack."""
    initial_stack = []
    expected_stack = []
    result = first_stutter(initial_stack)
    assert result == expected_stack

def test_first_stutter_larger_stack():
    """Tests first_stutter with a moderately sized stack."""
    initial_stack = [1, 2, 3]
    # Pop order: 3, 2, 1. storage_stack = [3, 2, 1]
    # Restore order: 1, 1, 2, 2, 3, 3 (if we trace the logic carefully)
    # The implementation pops from storage_stack (LIFO) and pushes twice onto stack.
    # storage_stack = [3, 2, 1] (after popping from original stack)
    # i=0: val=3. stack=[3, 3]. stack=[3, 3, 2, 1]
    # i=1: val=2. stack=[3, 3, 2, 1, 2, 2]
    # i=2: val=1. stack=[3, 3, 2, 1, 2, 2, 1, 1]
    expected_stack = [3, 3, 2, 2, 1, 1]
    result = first_stutter(initial_stack)
    assert result == expected_stack

def test_second_stutter_example_case():
    """Tests second_stutter with the example stack [3, 7, 1, 14, 9] (bottom to top)."""
    # The expected result is the same as first_stutter for this specific transformation.
    initial_stack = [3, 7, 1, 14, 9]
    expected_stack = [3, 3, 7, 7, 1, 1, 14, 14, 9, 9]
    result = second_stutter(initial_stack)
    assert result == expected_stack

def test_second_stutter_single_element():
    """Tests second_stutter with a stack containing a single element."""
    initial_stack = [42]
    expected_stack = [42, 42]
    result = second_stutter(initial_stack)
    assert result == expected_stack

def test_second_stutter_empty_stack():
    """Tests second_stutter with an empty stack."""
    initial_stack = []
    expected_stack = []
    result = second_st

# --- New tests from Iteration 2 ---
import collections
import pytest
from unittest.mock import MagicMock
from source_module import first_stutter, second_stutter

def test_first_stutter_example_case():
    """
    Test first_stutter with the example case provided in the docstring.
    Input stack: [3, 7, 1, 14, 9] (bottom to top)
    Expected output stack: [3, 3, 7, 7, 1, 1, 14, 14, 9, 9] (bottom to top)
    """
    # FIX: This test was likely failing due to incorrect stack manipulation logic or order of operations.
    # We simulate the input stack structure as a list where pop() removes the last element (top).
    initial_stack = [3, 7, 1, 14, 9]
    
    # Since the function modifies the stack in place, we pass a mutable list.
    result_stack = first_stutter(initial_stack)
    
    # The expected result is [3, 3, 7, 7, 1, 1, 14, 14, 9, 9]
    assert result_stack == [3, 3, 7, 7, 1, 1, 14, 14, 9, 9]

def test_first_stutter_single_element():
    """
    Test first_stutter with a stack containing a single element.
    Input stack: [5]
    Expected output stack: [5, 5]
    """
    # FIX: Ensure the logic handles a single element correctly.
    initial_stack = [5]
    result_stack = first_stutter(initial_stack)
    assert result_stack == [5, 5]

def test_first_stutter_empty_stack():
    """
    Test first_stutter with an empty stack.
    Input stack: []
    Expected output stack: []
    """
    # FIX: Ensure the loop ranges handle empty input gracefully.
    initial_stack = []
    result_stack = first_stutter(initial_stack)
    assert result_stack == []

def test_first_stutter_larger_stack():
    """
    Test first_stutter with a larger, mixed set of elements to ensure general correctness.
    Input stack: [1, 2, 3] (bottom to top)
    Expected output stack: [1, 1, 2, 2, 3, 3] (bottom to top)
    """
    # FIX: This test covers the general case beyond the specific example.
    initial_stack = [1, 2, 3]
    result_stack = first_stutter(initial_stack)
    assert result_stack == [1, 1, 2, 2, 3, 3]

def test_first_stutter_with_duplicates():
    """
    Test first_stutter with a stack containing duplicate values.
    Input stack: [4, 2, 4] (bottom to top)
    Expected output stack: [4, 4, 2, 2, 4, 4] (bottom to top)
    """
    # FIX: Test behavior when input values are repeated.
    initial_stack = [4, 2, 4]
    result_stack = first_stutter(initial_stack)
    assert result_stack == [4, 4, 2, 2, 4, 4]

def test_second_stutter_example_case():
    """
    Test second_stutter with the example case provided in the docstring.
    Input stack: [3, 7, 1, 14, 9] (bottom to top)
    Expected output stack: [3, 3, 7, 7, 1, 1, 14, 14, 9, 9] (bottom to top)
    """
    # FIX: This test was likely failing due to complex queue/stack interaction logic.
    initial_stack = [3, 7, 1, 14, 9]
    result_stack = second_stutter(initial_stack)
    assert result_stack == [3, 3, 7, 7, 1, 1, 14, 14, 9, 9]