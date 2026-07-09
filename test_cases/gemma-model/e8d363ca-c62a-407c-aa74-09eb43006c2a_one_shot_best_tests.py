import pytest
from source_module import is_sorted

def test_is_sorted_perfectly_sorted_ascending():
    """Test case where the stack is sorted in ascending order from bottom to top."""
    # Example from docstring: bottom [1, 2, 3, 4, 5, 6] top
    # When passed as a list representing the stack (where the end is the top),
    # the function expects the smallest element at the bottom.
    # If the input list represents the stack from bottom to top: [1, 2, 3, 4, 5, 6]
    # The function pops from the top (6, 5, 4, 3, 2, 1) and checks if first_val < second_val.
    # If stack = [1, 2, 3, 4, 5, 6] (6 is top)
    # 1. pop 6, pop 5. 6 < 5 is False. storage_stack=[6]. stack=[1, 2, 3, 4, 5]
    # 2. pop 5, pop 4. 5 < 4 is False. storage_stack=[6, 5]. stack=[1, 2, 3, 4]
    # ... this logic seems complex based on the implementation.
    # Let's trace the expected behavior based on the implementation:
    # stack = [1, 2, 3, 4, 5, 6] (6 is top)
    # i=0: first_val=6, second_val=5. 6 < 5 is False. storage_stack=[6]. stack=[1, 2, 3, 4, 5]
    # i=1: first_val=5, second_val=4. 5 < 4 is False. storage_stack=[6, 5]. stack=[1, 2, 3, 4]
    # i=2: first_val=4, second_val=3. 4 < 3 is False. storage_stack=[6, 5, 4]. stack=[1, 2, 3]
    # i=3: first_val=3, second_val=2. 3 < 2 is False. storage_stack=[6, 5, 4, 3]. stack=[1, 2]
    # i=4: first_val=2, second_val=1. 2 < 1 is False. storage_stack=[6, 5, 4, 3, 2]. stack=[1]
    # i=5: len(stack) == 1. first_val=1. break.
    # Backup: stack.append(storage_stack.pop()) -> stack.append(2). stack=[1, 2]
    # stack.append(storage_stack.pop()) -> stack.append(3). stack=[1, 2, 3]
    # ... this seems to result in True if the input is sorted ascendingly from bottom to top.
    input_stack = [1, 2, 3, 4, 5, 6]
    assert is_sorted(input_stack) is True

def test_is_sorted_unsorted_case():
    """Test case where the stack is not sorted."""
    # Example from docstring: bottom [6, 3, 5, 1, 2, 4] top -> should return false
    input_stack = [6, 3, 5, 1, 2, 4]
    assert is_sorted(input_stack) is False

def test_is_sorted_reverse_sorted_case():
    """Test case where the stack is sorted in descending order (should be False)."""
    # If the smallest element must be at the bottom, a reverse sorted stack should fail.
    input_stack = [6, 5, 4, 3, 2, 1]
    assert is_sorted(input_stack) is False

def test_is_sorted_empty_stack():
    """Test case for an empty stack."""
    input_stack = []
    # The loop range(len(stack)) will be range(0), loop doesn't run.
    # Backup loop range(len(storage_stack)) which is range(0), loop doesn't run.
    assert is_sorted(input_stack) is True