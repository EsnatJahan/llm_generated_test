import pytest
from source_module import cramers_rule_2x2

def test_cramers_rule_2x2_known_cases():
    """Tests the function against known correct results from documentation."""
    # Test case 1: (0.0, 0.0)
    assert cramers_rule_2x2([2, 3, 0], [5, 1, 0]) == (0.0, 0.0)
    # Test case 2: (13.0, 12.5)
    assert cramers_rule_2x2([0, 4, 50], [2, 0, 26]) == (13.0, 12.5)
    # Test case 3: (4.0, -7.0)
    assert cramers_rule_2x2([11, 2, 30], [1, 0, 4]) == (4.0, -7.0)
    # Test case 4: (2.0, -1.0)
    assert cramers_rule_2x2([4, 7, 1], [1, 2, 0]) == (2.0, -1.0)

def test_cramers_rule_2x2_infinite_solutions():
    """Tests the case where the system has infinite solutions (Consistent system)."""
    # Example from doctest: [1, 2, 3], [1, 2, 3]
    with pytest.raises(ValueError, match="Infinite solutions. \(Consistent system\)"):
        cramers_rule_2x2([1, 2, 3], [1, 2, 3])

def test_cramers_rule_2x2_no_solution():
    """Tests the case where the system is inconsistent (No solution)."""
    # Example from doctest: [1, 2, 3], [2, 4, 7]
    with pytest.raises(ValueError, match="No solution. \(Inconsistent system\)"):
        cramers_rule_2x2([1, 2, 3], [2, 4, 7])
    # Example from doctest: [0, 4, 50], [0, 3, 99]
    with pytest.raises(ValueError, match="No solution. \(Inconsistent system\)"):
        cramers_rule_2x2([0, 4, 50], [0, 3, 99])
    # Example from doctest: [0, 1, 6], [0, 0, 3]
    with pytest.raises(ValueError, match="No solution. \(Inconsistent system\)"):
        cramers_rule_2x2([0, 1, 6], [0, 0, 3])

def test_cramers_rule_2x2_invalid_input_length():
    """Tests that a ValueError is raised if input lists do not have length 3."""
    with pytest.raises(ValueError, match="Please enter a valid equation."):
        cramers_rule_2x2([1, 2], [3, 4, 5])

def test_cramers_rule_2x2_invalid_input_length_mismatch():
    """Tests that a ValueError is raised if input lists have different lengths."""
    with pytest.raises(ValueError, match="Please enter a valid equation."):
        cramers_rule_2x2([1, 2, 3], [4, 5])

def test_cramers_rule_2x2_both_a_and_b_zero():
    """Tests the case where both equations have a=0 and b=0."""
    # Example from doctest: [0, 0, 6], [0, 0, 3]
    with pytest.raises(ValueError, match="Both a & b of two equations can't be zero."):
        cramers_rule_2x2([0, 0, 6], [0, 0, 3])

def test_cramers_rule_2x2_determinant_zero_inconsistent():
    """Tests a case where determinant is zero but determinants_x and_y are not zero (No solution)."""
    # We construct a case where det=0, det_x != 0, det_y != 0