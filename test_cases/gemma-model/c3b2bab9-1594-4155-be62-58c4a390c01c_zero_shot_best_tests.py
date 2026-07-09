import collections
import pytest
from source_module import first_switch_pairs, second_switch_pairs

def test_first_switch_pairs_even_length():
    """Test first_switch_pairs with an even number of elements."""
    # Initial stack: bottom [3, 8, 17, 9, 1, 10] top
    # Stack representation (LIFO): [10, 1, 9, 17, 8, 3] (Top is 10)
    # Pairs to switch: (3, 8), (17, 9), (1, 10) -> Wait, the description implies bottom-up pairing.
    # If stack is [B, ..., T], pairs are (B[0], B[1]), (B[2], B[3]), etc.
    # Initial stack: [3, 8, 17, 9, 1, 10] (Bottom to Top)
    # Pairs: (3, 8), (17, 9), (1, 10)
    # Expected result: [8, 3, 9, 17, 10, 1] (Bottom to Top)

    initial_stack = [3, 8, 17, 9, 1, 10]
    expected_stack = [8, 3, 9, 17, 10, 1]
    result_stack = first_switch_pairs(initial_stack)
    assert result_stack == expected_stack

def test_first_switch_pairs_odd_length():
    """Test first_switch_pairs with an odd number of elements."""
    # Initial stack: bottom [3, 8, 17, 9, 1] top
    # Pairs to switch: (3, 8), (17, 9). 1 remains at the top.
    # Expected result: [8, 3, 9, 17, 1] (Bottom to Top)

    initial_stack = [3, 8, 17, 9, 1]
    expected_stack = [8, 3, 9, 17, 1]
    result_stack = first_switch_pairs(initial_stack)
    assert result_stack == expected_stack

def test_first_switch_pairs_single_element():
    """Test first_switch_pairs with a single element."""
    initial_stack = [5]
    expected_stack = [5]
    result_stack = first_switch_pairs(initial_stack)
    assert result_stack == expected_stack

def test_first_switch_pairs_empty_stack():
    """Test first_switch_pairs with an empty stack."""
    initial_stack = []
    expected_stack = []
    result_stack = first_switch_pairs(initial_stack)
    assert result_stack == expected_stack

def test_first_switch_pairs_two_elements():
    """Test first_switch_pairs with exactly two elements."""
    # Initial stack: [A, B] (Bottom=A, Top=B)
    # Pair: (A, B) -> [B, A]
    initial_stack = [1, 2]
    expected_stack = [2, 1]
    result_stack = first_switch_pairs(initial_stack)
    assert result_stack == expected_stack

def test_first_switch_pairs_four_elements():
    """Test first_switch_pairs with four elements."""
    # Initial stack: [A, B, C, D]
    # Pairs: (A, B), (C, D) -> [B, A, D, C]
    initial_stack = [1, 2, 3, 4]
    expected_stack = [2, 1, 4, 3]
    result_stack = first_switch_pairs(initial_stack)
    assert result_stack == expected_stack

def test_second_switch_pairs_even_length():
    """Test second_switch_pairs with an even number of elements."""
    # Initial stack: [3, 8, 17, 9, 1, 10] (Bottom to Top)
    # Expected result: [8, 3, 9, 17, 10, 1]

# --- New tests from Iteration 2 ---
import collections
import pytest
from unittest.mock import MagicMock
from source_module import first_switch_pairs, second_switch_pairs

def test_first_switch_pairs_example_case():
    """
    FIX: Test the primary example provided in the docstring to ensure correct pair switching.
    Initial stack: [3, 8, 17, 9, 1, 10] (bottom to top)
    Expected result: [8, 3, 9, 17, 10, 1] (bottom to top)
    """
    # Setup: Stack is [3, 8, 17, 9, 1, 10] (10 is top)
    stack = [3, 8, 17, 9, 1, 10]
    expected = [8, 3, 9, 17, 10, 1]
    result = first_switch_pairs(stack)
    assert result == expected

def test_first_switch_pairs_odd_length_case():
    """
    FIX: Test the case where the stack has an odd number of elements, ensuring the top element is not moved.
    Initial stack: [3, 8, 17, 9, 1] (1 is top)
    Expected result: [8, 3, 9, 17, 1] (1 remains at the top after processing pairs)
    """
    # Setup: Stack is [3, 8, 17, 9, 1] (1 is top)
    stack = [3, 8, 17, 9, 1]
    expected = [8, 3, 9, 17, 1]
    result = first_switch_pairs(stack)
    assert result == expected

def test_first_switch_pairs_empty_stack():
    """
    FIX: Test the edge case of an empty input stack.
    """
    # Setup: Empty stack
    stack = []
    expected = []
    result = first_switch_pairs(stack)
    assert result == expected

def test_first_switch_pairs_single_element():
    """
    FIX: Test the edge case of a stack with a single element.
    """
    # Setup: Stack is [5] (5 is top)
    stack = [5]
    expected = [5]
    result = first_switch_pairs(stack)
    assert result == expected

def test_first_switch_pairs_two_elements():
    """
    FIX: Test a simple case with exactly two elements.
    Initial stack: [A, B] (B is top)
    Expected result: [B, A]
    """
    # Setup: Stack is [A, B] (B is top)
    stack = [1, 2]
    expected = [2, 1]
    result = first_switch_pairs(stack)
    assert result == expected

def test_first_switch_pairs_four_elements():
    """
    FIX: Test a case with four elements (two pairs).
    Initial stack: [A, B, C, D] (D is top)
    Pairs: (A, B) and (C, D)
    Expected result: [B, A, D, C]
    """
    # Setup: Stack is [1, 2, 3, 4] (4 is top)
    stack = [1, 2, 3, 4]
    expected = [2, 1, 4, 3]
    result = first_switch_pairs(stack)
    assert result == expected

def test_first_switch_pairs_three_elements():
    """
    FIX: Test an odd length case with three elements.
    Initial stack: [A, B, C] (C is top)
    Pair: (A, B). C should remain at the top.
    Expected result: [B, A, C]
    """
    # Setup: Stack is [1, 2, 3] (3 is top)
    stack = [1, 2, 3]
    expected = [2, 1, 3]
    result = first_switch_pairs(stack)
    assert result == expected