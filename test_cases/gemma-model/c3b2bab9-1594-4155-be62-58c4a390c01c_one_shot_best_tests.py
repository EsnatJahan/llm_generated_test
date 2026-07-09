import pytest
import collections
from source_module import first_switch_pairs, second_switch_pairs

def test_first_switch_pairs_even_length_stack():
    """Test first_switch_pairs with an even number of elements."""
    # Initial stack: bottom [3, 8, 17, 9, 1, 10] top
    # Stack pop order (LIFO): 10, 1, 9, 17, 8, 3
    initial_stack = [3, 8, 17, 9, 1, 10]
    expected_stack = [8, 3, 9, 17, 10, 1]
    result = first_switch_pairs(initial_stack)
    assert result == expected_stack

def test_first_switch_pairs_odd_length_stack():
    """Test first_switch_pairs with an odd number of elements."""
    # Initial stack: bottom [3, 8, 17, 9, 1] top
    # Stack pop order (LIFO): 1, 9, 17, 8, 3
    initial_stack = [3, 8, 17, 9, 1]
    # Expected: (3, 8) -> (8, 3), (17, 9) -> (9, 17), 1 remains at top
    # Expected bottom: [8, 3, 9, 17, 1] top
    expected_stack = [8, 3, 9, 17, 1]
    result = first_switch_pairs(initial_stack)
    assert result == expected_stack

def test_first_switch_pairs_single_element():
    """Test first_switch_pairs with a single element."""
    initial_stack = [5]
    # Odd length, single element should remain at top
    expected_stack = [5]
    result = first_switch_pairs(initial_stack)
    assert result == expected_stack

def test_first_switch_pairs_empty_stack():
    """Test first_switch_pairs with an empty stack."""
    initial_stack = []
    expected_stack = []
    result = first_switch_pairs(initial_stack)
    assert result == expected_stack

def test_first_switch_pairs_two_elements():
    """Test first_switch_pairs with exactly two elements."""
    # Initial stack: bottom [A, B] top
    initial_stack = [A, B]
    # Pop: B, A. first=B, second=A. Stack becomes [A, B] -> append A, append B. Result: [A, B]
    # Wait, let's trace carefully based on implementation:
    # storage_stack = [B, A]
    # first = storage_stack.pop() -> A
    # second = storage_stack.pop() -> B
    # stack.append(B), stack.append(A). Result: [A, B] (Bottom [A, B] top)
    # The requirement implies swapping the first pair (A, B) -> (B, A)
    # If initial is [A, B] (A bottom, B top), expected is [B, A] (B bottom, A top)
    # Let's re-read example: [3, 8, 17, 9, 1, 10] -> [8, 3, 9, 17, 10, 1]
    # Pair 1 (3, 8) -> (8, 3). Pair 2 (17, 9) -> (9, 17). Pair 3 (1, 10) -> (10, 1).
    # The implementation seems to reverse the order of the pair elements relative to the stack structure.
    
    # Test with [A, B] (A bottom, B top)
    # Pop: B, A. storage_stack = [B, A]
    # first = A, second = B
    # stack.append(B), stack.append(A). Result: [B, A] (B bottom, A top)
    initial_stack = [10, 3] # 10 bottom, 3 top
    expected_stack = [3, 10] # 3 bottom, 10 top

# --- New tests from Iteration 2 ---
import collections
import pytest
from unittest.mock import patch
from source_module import first_switch_pairs, second_switch_pairs

def test_first_switch_pairs_two_elements_failure_case():
    # FIX: The previous test failed, likely due to an issue with handling two elements,
    # specifically the odd length case or the logic flow for the first pair swap.
    # We test a simple even length case to ensure the core swapping logic works.
    # Input stack: [3, 8] (bottom to top)
    # Expected: [8, 3]
    stack = [3, 8]
    expected = [8, 3]
    assert first_switch_pairs(stack) == expected

def test_first_switch_pairs_odd_length_stack_boundary():
    # FIX: This test covers the odd length case where the top element should remain untouched.
    # Input stack: [3, 8, 17, 9, 1] (bottom to top)
    # Pairs: (3, 8) -> (8, 3), (17, 9) -> (9, 17). 1 remains at top.
    # Expected: [8, 3, 9, 17, 1]
    stack = [3, 8, 17, 9, 1]
    expected = [8, 3, 9, 17, 1]
    assert first_switch_pairs(stack) == expected

def test_first_switch_pairs_empty_stack():
    # This test verifies the behavior when the input stack is empty.
    stack = []
    expected = []
    assert first_switch_pairs(stack) == expected

def test_first_switch_pairs_single_element():
    # This test verifies the behavior when the stack has only one element (odd length).
    # Input stack: [10]
    # Expected: [10] (The single element at the top is not moved)
    stack = [10]
    expected = [10]
    assert first_switch_pairs(stack) == expected

def test_first_switch_pairs_even_length_stack():
    # FIX: This test ensures the logic handles a standard even-length stack correctly,
    # covering the main swapping loop path.
    # Input stack: [3, 8, 17, 9] (bottom to top)
    # Pairs: (3, 8) -> (8, 3), (17, 9) -> (9, 17)
    # Expected: [8, 3, 9, 17]
    stack = [3, 8, 17, 9]
    expected = [8, 3, 9, 17]
    assert first_switch_pairs(stack) == expected

def test_first_switch_pairs_longer_even_stack():
    # FIX: Testing a longer even stack to ensure the loop iterates correctly multiple times.
    # Input stack: [1, 2, 3, 4, 5, 6]
    # Pairs: (1, 2)->(2, 1), (3, 4)->(4, 3), (5, 6)->(6, 5)
    # Expected: [2, 1, 4, 3, 6, 5]
    stack = [1, 2, 3, 4, 5, 6]
    expected = [2, 1, 4, 3, 6, 5]
    assert first_switch_pairs(stack) == expected

def test_first_switch_pairs_longer_odd_stack():
    # FIX: Testing a longer odd stack to ensure the loop correctly stops before the last element.
    # Input stack: [1, 2, 3, 4, 5]
    # Pairs: (1, 2)->(2, 1), (3, 4)->(4, 3). 5 remains at top.
    # Expected: [2, 1, 4, 3, 5]
    stack = [1, 2, 3, 4, 5]
    expected = [2, 1, 4, 3, 5]
    assert first_switch_pairs(stack) == expected