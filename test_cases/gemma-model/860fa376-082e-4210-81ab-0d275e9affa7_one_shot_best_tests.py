import pytest
from source_module import generate_parentheses_iterative

def test_generate_parentheses_length_3_known_result():
    """Test generate_parentheses_iterative for length 3, checking against known result."""
    expected = ['()()()', '()(())', '(())()', '(()())', '((()))']
    result = generate_parentheses_iterative(3)
    assert result == expected

def test_generate_parentheses_length_2_known_result():
    """Test generate_parentheses_iterative for length 2, checking against known result."""
    expected = ['()()', '(())']
    result = generate_parentheses_iterative(2)
    assert result == expected

def test_generate_parentheses_length_1_known_result():
    """Test generate_parentheses_iterative for length 1, checking against known result."""
    expected = ['()']
    result = generate_parentheses_iterative(1)
    assert result == expected

def test_generate_parentheses_length_0_edge_case():
    """Test generate_parentheses_iterative for length 0, checking against known result."""
    expected = ['']
    result = generate_parentheses_iterative(0)
    assert result == expected

def test_generate_parentheses_length_0_boundary():
    """Test boundary condition for length 0."""
    assert generate_parentheses_iterative(0) == ['']

def test_generate_parentheses_length_4():
    """Test a case for length 4 to ensure general functionality."""
    # Manually verifying expected result for length 4 (Catalan number C_2 = 2, C_3 = 5, C_4 = 14)
    # The number of combinations for length N is the N-th Catalan number.
    # C(4) = 14.
    result = generate_parentheses_iterative(4)
    assert len(result) == 14
    # Check if the result contains valid strings (basic structural check)
    for s in result:
        assert len(s) == 8
        assert s.count('(') == 4
        assert s.count(')') == 4