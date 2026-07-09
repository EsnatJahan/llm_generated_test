import pytest
from source_module import cramers_rule_2x2

def test_cramers_rule_2x2_known_cases_consistent():
    """Tests known cases where a unique solution exists."""
    # Test case 1: Expected (0.0, 0.0)
    assert cramers_rule_2x2([2, 3, 0], [5, 1, 0]) == (0.0, 0.0)

    # Test case 2: Expected (13.0, 12.5)
    assert cramers_rule_2x2([0, 4, 50], [2, 0, 26]) == (13.0, 12.5)

    # Test case 3: Expected (4.0, -7.0)
    assert cramers_rule_2x2([11, 2, 30], [1, 0, 4]) == (4.0, -7.0)

    # Test case 4: Expected (2.0, -1.0)
    assert cramers_rule_2x2([4, 7, 1], [1, 2, 0]) == (2.0, -1.0)

def test_cramers_rule_2x2_infinite_solutions():
    """Tests cases resulting in infinite solutions (determinant=0, Dx=0, Dy=0)."""
    # Test case: [1, 2, 3], [1, 2, 3] -> Infinite solutions
    with pytest.raises(ValueError, match="Infinite solutions. \(Consistent system\)"):
        cramers_rule_2x2([1, 2, 3], [1, 2, 3])

def test_cramers_rule_2x2_no_solution():
    """Tests cases resulting in no solution (determinant=0, Dx!=0 or Dy!=0)."""
    # Test case: [1, 2, 3], [2, 4, 7] -> No solution
    with pytest.raises(ValueError, match="No solution. \(Inconsistent system\)"):
        cramers_rule_2x2([1, 2, 3], [2, 4, 7])

    # Test case: [0, 4, 50], [0, 3, 99] -> No solution
    with pytest.raises(ValueError, match="No solution. \(Inconsistent system\)"):
        cramers_rule_2x2([0, 4, 50], [0, 3, 99])

    # Test case: [0, 1, 6], [0, 0, 3] -> No solution
    with pytest.raises(ValueError, match="No solution. \(Inconsistent system\)"):
        cramers_rule_2x2([0, 1, 6], [0, 0, 3])

def test_cramers_rule_2x2_invalid_input_length():
    """Tests input validation for incorrect list lengths."""
    # Equation 1 too short
    with pytest.raises(ValueError, match="Please enter a valid equation."):
        cramers_rule_2x2([1, 2], [1, 2, 3])

    # Equation 2 too long
    with pytest.raises(ValueError, match="Please enter a valid equation."):
        cramers_rule_2x2([1, 2, 3], [1, 2, 3, 4])

    # Length mismatch
    with pytest.raises(ValueError, match="Please enter a valid equation."):
        cramers_rule_2x2([1, 2, 3], [1, 2])

def test_cramers_rule_2x2_both_a_and_b_zero():
    """Tests input validation when both 'a' and 'b' coefficients are zero."""
    # Test case: [0, 0, 6], [0, 0, 3] -> Both a & b of two equations can't be zero.
    with pytest.raises(ValueError, match="Both a & b of two equations can't be zero."):
        cramers_rule_2x2([0, 0, 6], [0, 0, 3])