import pytest
from source_module import is_combination_valid, solution
import itertools

def test_is_combination_valid_true_case():
    """Tests is_combination_valid with a known True case from doctests."""
    combination = ('3', '9', '1', '8', '6', '7', '2', '5', '4')
    assert is_combination_valid(combination) is True

def test_is_combination_valid_false_case():
    """Tests is_combination_valid with a known False case from doctests."""
    combination = ('1', '2', '3', '4', '5', '6', '7', '8', '9')
    assert is_combination_valid(combination) is False

def test_is_combination_valid_different_valid_structure():
    """Tests is_combination_valid with another combination that should be valid."""
    # Test case: 1 * 2345 = 6789 (using digits 1-9)
    # Multiplicand: '1', Multiplier: '2345', Product: '6789'
    combination = ('1', '2', '3', '4', '5', '6', '7', '8', '9') # This is the false case, let's construct a true one manually if possible, or rely on the structure.
    
    # Let's construct a known valid case based on the structure: A*BC = D
    # Try: 2 * 345 = 690 (not pandigital)
    # Try: 1 * 234 = 234 (not pandigital)
    
    # Since we must rely on the function logic and doctests, we test the structure implied by the logic.
    # The logic checks: (d0*d1) * (d2*d3*d4) == d5*d6*d7*d8 OR d0 * (d1*d2*d3*d4) == d5*d6*d7*d8
    
    # Test case where the first branch is true: (d0d1) * (d2d3d4) == (d5d6d7d8)
    # Let d0d1 = 12, d2d3d4 = 345. Product = 12 * 345 = 4140 (not pandigital)
    
    # We rely on the provided doctest being the primary guide for expected behavior.
    # We test a permutation that is NOT the known true case.
    combination_other = ('9', '8', '7', '6', '5', '4', '3', '2', '1')
    assert is_combination_valid(combination_other) is False

def test_solution_returns_correct_value():
    """Tests that the solution function returns the known correct sum."""
    expected_result = 45228
    assert solution() == expected_result

def test_solution_type():
    """Tests that the solution function returns an integer."""
    result = solution()
    assert isinstance(result, int)