import pytest
import collections
from source_module import first_stutter, second_stutter

def test_first_stutter_normal_case():
    """Test first_stutter with a standard list of integers."""
    initial_stack = [3, 7, 1, 14, 9]
    # The description implies the input stack is [bottom, ..., top].
    # stack.pop() retrieves the top element first.
    # Input: [3, 7, 1, 14, 9] (9 is top)
    # Step 1: Move to storage_stack (LIFO order of popping)
    # storage_stack will be [9, 14, 1, 7, 3] (if we pop 9, then 14, etc.)
    # Let's trace based on the code:
    # stack = [3, 7, 1, 14, 9]
    # storage_stack = []
    # i=0: storage_stack.append(stack.pop()) -> storage_stack = [9], stack = [3, 7, 1, 14]
    # i=1: storage_stack.append(stack.pop()) -> storage_stack = [9, 14], stack = [3, 7, 1]
    # i=2: storage_stack.append(stack.pop()) -> storage_stack = [9, 14, 1], stack = [3, 7]
    # i=3: storage_stack.append(stack.pop()) -> storage_stack = [9, 14, 1, 7], stack = [3]
    # i=4: storage_stack.append(stack.pop()) -> storage_stack = [9, 14, 1, 7, 3], stack = []
    #
    # Step 2: Restore to stack (LIFO order of popping from storage_stack)
    # storage_stack = [9, 14, 1, 7, 3]
    # i=0: val = storage_stack.pop() (3). stack.append(3), stack.append(3). stack = [3, 3]
    # i=1: val = storage_stack.pop() (7). stack.append(7), stack.append(7). stack = [3, 3, 7, 7]
    # i=2: val = storage_stack.pop() (1). stack.append(1), stack.append(1). stack = [3, 3, 7, 7, 1, 1]
    # i=3: val = storage_stack.pop() (14). stack.append(14), stack.append(14). stack = [3, 3, 7, 7, 1, 1, 14, 14]
    # i=4: val = storage_stack.pop() (9). stack.append(9), stack.append(9). stack = [3, 3, 7, 7, 1, 1, 14, 14, 9, 9]
    #
    # Expected result matches the example description.
    expected_stack = [3, 3, 7, 7, 1, 1, 14, 14, 9, 9]
    result = first_stutter(initial_stack)
    assert result == expected_stack

def test_first_stutter_empty_stack():
    """Test first_stutter with an empty stack."""
    initial_stack = []
    expected_stack = []
    result = first_stutter(initial_stack)
    assert result == expected_stack

def test_first_stutter_single_element():
    """Test first_stutter with a stack containing a single element."""
    initial_stack = [42]
    # Step 1: storage_stack = [42], stack = []
    # Step 2: val = 42. stack = [42, 42]
    expected_stack = [42, 42]
    result = first_stutter(initial_stack)
    assert result == expected_stack

def test_second_stutter_normal_case():
    """Test second_stutter with a standard list of integers."""
    # Input stack: [3, 7, 1, 1

# --- New tests from Iteration 2 ---
import collections
import pytest
from unittest.mock import MagicMock
from source_module import first_stutter, second_stutter

def test_first_stutter_normal_case_with_specific_order():
    """
    FIX: Test the first_stutter with a specific stack order to ensure the logic
    correctly handles the popping and appending sequence described in the docstring.
    The example implies LIFO behavior for the input stack.
    """
    # Setup: Input stack is [3, 7, 1, 14, 9] (bottom to top)
    # When stack.pop() is called, it gets 9, then 14, then 1, then 7, then 3.
    # storage_stack will be [9, 14, 1, 7, 3] (bottom to top of storage_stack)
    initial_stack = [3, 7, 1, 14, 9]
    
    result_stack = first_stutter(initial_stack)
    
    # Expected result: [3, 3, 7, 7, 1, 1, 14, 14, 9, 9] (bottom to top)
    assert result_stack == [3, 3, 7, 7, 1, 1, 14, 14, 9, 9]

def test_first_stutter_empty_stack():
    """
    FIX: This test is kept for completeness, ensuring the empty stack case works,
    which was likely already passing but is crucial for coverage.
    """
    initial_stack = []
    result_stack = first_stutter(initial_stack)
    assert result_stack == []

def test_first_stutter_single_element():
    """
    FIX: This test is kept for completeness, ensuring the single element case works.
    """
    initial_stack = [42]
    result_stack = first_stutter(initial_stack)
    assert result_stack == [42, 42]

def test_first_stutter_with_duplicates():
    """
    FIX: Test first_stutter with a stack containing duplicate values to ensure
    the doubling logic works correctly.
    """
    initial_stack = [5, 5, 2]
    # Pop order: 2, 5, 5. storage_stack: [2, 5, 5]
    # Re-append order: 5, 5, 2, 2, 5, 5
    result_stack = first_stutter(initial_stack)
    assert result_stack == [5, 5, 2, 2, 5, 5]

def test_second_stutter_normal_case():
    """
    FIX: This test is kept for completeness, ensuring the second_stutter works
    for a standard case.
    """
    # Setup: Input stack is [3, 7, 1, 14, 9] (bottom to top)
    initial_stack = [3, 7, 1, 14, 9]
    result_stack = second_stutter(initial_stack)
    
    # Tracing second_stutter:
    # 1. q gets [9, 14, 1, 7, 3] (from stack pop)
    # 2. stack is now []
    # 3. stack.append(q.pop()) -> stack=[3], q=[9, 14, 1, 7]
    # 4. stack.append(q.pop()) -> stack=[3, 7], q=[9, 14, 1]
    # 5. stack.append(q.pop()) -> stack=[3, 7, 1], q=[9, 14]
    # 6. stack.append(q.pop()) -> stack=[3, 7, 1, 14], q=[9]
    # 7. stack.append(q.pop()) -> stack=[3, 7, 1, 14, 9], q=[] (This is the reversed stack)
    # 8. q gets [9, 14, 1, 7, 3] (from stack pop)
    # 9. Double: 3, 3, 7, 7, 1, 1, 14, 14