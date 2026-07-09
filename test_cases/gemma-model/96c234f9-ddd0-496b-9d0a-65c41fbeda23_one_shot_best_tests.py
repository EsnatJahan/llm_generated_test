from itertools import permutations
import pytest
from source_module import solution, generate_gon_ring, is_magic_gon

def test_solution_gon_side_3_known_value():
    """Test solution for gon_side=3 against known value."""
    assert solution(3) == 432621513

def test_solution_gon_side_4_known_value():
    """Test solution for gon_side=4 against known value."""
    assert solution(4) == 426561813732

def test_solution_gon_side_5_known_value():
    """Test solution for gon_side=5 against known value."""
    # Based on the docstring, solution() implies gon_side=5 if called without arguments
    # The known value for solution() is 6531031914842725
    assert solution() == 6531031914842725

def test_solution_invalid_gon_side_too_small():
    """Test that solution raises ValueError for gon_side < 3."""
    with pytest.raises(ValueError, match="gon_side must be in the range \[3, 5\]"):
        solution(2)

def test_solution_invalid_gon_side_too_large():
    """Test that solution raises ValueError for gon_side > 5."""
    with pytest.raises(ValueError, match="gon_side must be in the range \[3, 5\]"):
        solution(6)

def test_generate_gon_ring_3_known_example():
    """Test generate_gon_ring for gon_side=3 with a known permutation."""
    perm = [4, 2, 3, 5, 1, 6]
    expected = [4, 2, 3, 5, 3, 1, 6, 1, 2]
    assert generate_gon_ring(3, perm) == expected

def test_generate_gon_ring_5_known_example():
    """Test generate_gon_ring for gon_side=5 with a known permutation."""
    perm = [6, 5, 4, 3, 2, 1, 7, 8, 9, 10]
    expected = [6, 5, 4, 3, 4, 2, 1, 2, 7, 8, 7, 9, 10, 9, 5]
    assert generate_gon_ring(5, perm) == expected

def test_is_magic_gon_true_case_1():
    """Test is_magic_gon for a known True case."""
    numbers = [4, 2, 3, 5, 3, 1, 6, 1, 2]
    assert is_magic_gon(numbers) is True

def test_is_magic_gon_true_case_2():
    """Test is_magic_gon for another known True case."""
    numbers = [4, 3, 2, 6, 2, 1, 5, 1, 3]
    assert is_magic_gon(numbers) is True

def test_is_magic_gon_true_case_3():
    """Test is_magic_gon for a third known True case."""
    numbers = [2, 3, 5, 4, 5, 1, 6, 1, 3]
    assert is_magic_gon(numbers) is True

def test_is_magic_gon_false_case():
    """Test is_magic_gon for a known False case."""
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    assert is_magic_gon(numbers) is False

def test_is_magic_gon_edge_case_too_short():
    """Test is_magic_gon raises ValueError for length not multiple of 3."""
    with pytest.raises(ValueError, match="a gon ring should have a length that is a multiple of 3"):
        is_magic_gon([1, 2])

def test_is_magic_gon_edge_case_single_element():
    """Test is_magic_gon raises ValueError for length 1."""

# --- New tests from Iteration 2 ---
from itertools import permutations
import pytest
from unittest.mock import patch
from source_module import solution, generate_gon_ring, is_magic_gon

def test_solution_edge_case_gon_side_3():
    """
    Test solution for gon_side=3, checking against the known doctest value.
    This ensures the main solution logic works for the smallest valid input.
    """
    assert solution(3) == 432621513

def test_solution_edge_case_gon_side_4():
    """
    Test solution for gon_side=4, checking against the known doctest value.
    This ensures the main solution logic works for the next valid input.
    """
    assert solution(4) == 426561813732

def test_solution_edge_case_gon_side_5():
    """
    Test solution for gon_side=5, checking against the known doctest value.
    This ensures the main solution logic works for the largest valid input.
    """
    assert solution(5) == 6531031914842725

def test_solution_invalid_gon_side_too_small():
    """
    Test that solution raises ValueError for gon_side < 3, as per docstring.
    """
    with pytest.raises(ValueError, match="gon_side must be in the range"):
        solution(2)

def test_solution_invalid_gon_side_too_large():
    """
    Test that solution raises ValueError for gon_side > 5, as per docstring.
    """
    with pytest.raises(ValueError, match="gon_side must be in the range"):
        solution(6)

def test_generate_gon_ring_3_known_example():
    """
    Test generate_gon_ring with the specific example from the docstring.
    This verifies the core ring generation logic for gon_side=3.
    """
    perm = [4, 2, 3, 5, 1, 6]
    expected = [4, 2, 3, 5, 3, 1, 6, 1, 2]
    assert generate_gon_ring(3, perm) == expected

def test_generate_gon_ring_5_known_example():
    """
    Test generate_gon_ring with the specific example from the docstring.
    This verifies the core ring generation logic for gon_side=5.
    """
    perm = [6, 5, 4, 3, 2, 1, 7, 8, 9, 10]
    expected = [6, 5, 4, 3, 4, 2, 1, 2, 7, 8, 7, 9, 10, 9, 5]
    assert generate_gon_ring(5, perm) == expected

def test_is_magic_gon_true_case_1():
    """
    Test is_magic_gon with the first known True case from the docstring.
    This verifies the logic for a valid magic ring structure.
    """
    numbers = [4, 2, 3, 5, 3, 1, 6, 1, 2]
    assert is_magic_gon(numbers) is True

def test_is_magic_gon_true_case_2():
    """
    Test is_magic_gon with the second known True case from the docstring.
    This verifies the logic for another valid magic ring structure.
    """
    numbers = [4, 3, 2, 6, 2, 1, 5, 1, 3]
    assert is_magic_gon(numbers) is True

def test_is_magic_gon_true_case_3():
    """
    Test is_magic_gon with the third known True case from the docstring.
    This verifies the logic for a third valid magic ring structure.
    """
    numbers = [2, 3, 5, 4, 5, 1, 6, 1, 3]
    assert is_magic_gon(numbers) is True

def test_is_magic_gon_false_case():
    """
    Test is_magic_gon with the known False case from the docstring.
    This verifies the logic for an invalid ring structure.
    """