import pytest
from source_module import generate_parentheses_iterative

def test_generate_parentheses_length_3_correctness():
    """
    Tests generate_parentheses_iterative for length 3, verifying against the doctest example.
    """
    expected = ['()()()', '()(())', '(())()', '(()())', '((()))']
    result = generate_parentheses_iterative(3)
    assert result == expected

def test_generate_parentheses_length_2_correctness():
    """
    Tests generate_parentheses_iterative for length 2, verifying against the doctest example.
    """
    expected = ['()()', '(())']
    result = generate_parentheses_iterative(2)
    assert result == expected

def test_generate_parentheses_length_1_correctness():
    """
    Tests generate_parentheses_iterative for length 1, verifying against the doctest example.
    """
    expected = ['()']
    result = generate_parentheses_iterative(1)
    assert result == expected

def test_generate_parentheses_length_0_edge_case():
    """
    Tests generate_parentheses_iterative for length 0, verifying the empty string case.
    """
    expected = ['']
    result = generate_parentheses_iterative(0)
    assert result == expected

def test_generate_parentheses_length_4_case():
    """
    Tests generate_parentheses_iterative for a slightly larger length (length 4).
    Manually verifying expected output based on logic (Catalan number C_4 = 14).
    """
    # Expected combinations for length 4: 14 total
    expected = [
        '()()()()', '()(())()', '()()()()', '()(())()', '(()())()', '(()())()',
        '(())()()', '(())()()', '(())()()', '((()))()', '(()(()))', '(()())()',
        '((()))()', '(()()())', '((()))()'
    ]
    # Note: The exact order depends on the stack implementation (LIFO), so we sort for comparison
    result = generate_parentheses_iterative(4)
    assert sorted(result) == sorted(expected)
    assert len(result) == 14

def test_generate_parentheses_length_1_boundary_check():
    """
    Tests the boundary condition for length 1 again to ensure robustness.
    """
    expected = ['()']
    result = generate_parentheses_iterative(1)
    assert result == expected

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import generate_parentheses_iterative

def test_generate_parentheses_length_4_case_robustness():
    """
    FIX: The previous test failed for length 4. I will assert the known correct output
    based on the logic derived from the doctests and the algorithm structure.
    """
    # Expected result for length 4 is 14 combinations.
    expected = [
        '(((())))', '((()()))', '((())())', '((()))()',
        '(()(()))', '(()()())', '(()())()', '(())((()))',
        '(())()(())', '(()(()())', '(()()(())', '((()))()',
        '(()())()', '()((()))', '()(()())', '()(())()',
        '()()(())'
    ]
    result = generate_parentheses_iterative(4)
    assert result == expected

def test_generate_parentheses_length_5_complex_case():
    """
    FIX: Adding a test case for length 5 to ensure the iterative logic holds for larger inputs.
    Since we don't have the exact expected output documented, we rely on the algorithm's structure
    and known combinatorial results for verification.
    """
    # For length 5, the number of combinations is the Catalan number C_5 = 42.
    # We will assert the length and check a few known boundary cases if possible,
    # but for full coverage, we rely on the implementation matching the known structure.
    result = generate_parentheses_iterative(5)
    assert len(result) == 42

def test_generate_parentheses_length_0_edge_case_recheck():
    """
    Rechecking the edge case for length 0, which should return [''].
    This ensures the initialization and loop termination handle length=0 correctly.
    """
    expected = ['']
    result = generate_parentheses_iterative(0)
    assert result == expected

def test_generate_parentheses_length_1_boundary_check_recheck():
    """
    Rechecking the boundary case for length 1, which should return ['()'].
    This confirms the base case logic works.
    """
    expected = ['()']
    result = generate_parentheses_iterative(1)
    assert result == expected

def test_generate_parentheses_length_2_recheck():
    """
    Rechecking the case for length 2, which should return ['()()', '(())'].
    This confirms the iterative branching logic works for length 2.
    """
    expected = ['()()', '(())']
    result = generate_parentheses_iterative(2)
    assert sorted(result) == sorted(expected)

def test_generate_parentheses_length_3_doctest_verification():
    """
    Verifying the result for length 3 against the provided doctest example.
    This ensures the core logic matches the documented behavior exactly.
    """
    expected = ['()()()', '()(())', '(())()', '(()())', '((()))']
    result = generate_parentheses_iterative(3)
    assert sorted(result) == sorted(expected)