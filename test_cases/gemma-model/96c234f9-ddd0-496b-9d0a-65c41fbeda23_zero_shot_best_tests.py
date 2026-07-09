from itertools import permutations
import pytest
from source_module import solution, generate_gon_ring, is_magic_gon

def test_solution_gon_side_3_known_value():
    """Test solution for gon_side=3 against known value."""
    expected = 432621513
    assert solution(3) == expected

def test_solution_gon_side_4_known_value():
    """Test solution for gon_side=4 against known value."""
    expected = 426561813732
    assert solution(4) == expected

def test_solution_no_argument_known_value():
    """Test solution with no argument (defaults to 5) against known value."""
    expected = 6531031914842725
    assert solution() == expected

def test_solution_invalid_gon_side_too_small():
    """Test that solution raises ValueError for gon_side < 3."""
    with pytest.raises(ValueError, match="gon_side must be in the range"):
        solution(2)

def test_solution_invalid_gon_side_too_large():
    """Test that solution raises ValueError for gon_side > 5."""
    with pytest.raises(ValueError, match="gon_side must be in the range"):
        solution(6)

def test_generate_gon_ring_3_known_example():
    """Test generate_gon_ring for gon_side=3 with a specific permutation."""
    perm = [4, 2, 3, 5, 1, 6]
    expected = [4, 2, 3, 5, 3, 1, 6, 1, 2]
    assert generate_gon_ring(3, perm) == expected

def test_generate_gon_ring_5_known_example():
    """Test generate_gon_ring for gon_side=5 with a specific permutation."""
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

def test_is_magic_gon_edge_case_single_element():
    """Test is_magic_gon raises ValueError for input length not multiple of 3."""
    with pytest.raises(ValueError, match="a gon ring should have a length that is a multiple of 3"):
        is_magic_gon([1])

def test_is_magic_gon_edge_case_empty_list():
    """Test is_magic_gon raises ValueError for empty list."""
    with pytest.raises(ValueError, match="a gon ring should have a length that is a multiple of 3"):
        is_magic_gon([])

# --- New tests from Iteration 2 ---
from itertools import permutations
import pytest
from unittest.mock import patch
from source_module import solution, generate_gon_ring, is_magic_gon

def test_solution_branch_handling_valid_inputs():
    """
    Test solution function for valid gon_side inputs (3, 4, 5) to ensure correct return values
    based on known doctest values.
    """
    # Test case for gon_side = 3
    assert solution(3) == 432621513
    # Test case for gon_side = 4
    assert solution(4) == 426561813732
    # Test case for default/unspecified gon_side (which defaults to 5 based on docstring logic)
    # Note: The docstring implies solution() calls solution(5) if no argument is passed,
    # as solution() calls solution() which defaults gon_side=5 in the implementation context.
    # Based on the provided code: solution() calls solution(5) implicitly if called without args,
    # but the implementation checks for gon_side < 3 or gon_side > 5.
    # The doctest solution() -> 6531031914842725 implies solution() calls solution(5).
    assert solution() == 6531031914842725

def test_solution_invalid_gon_side_raises_value_error():
    """
    Test that solution raises a ValueError when gon_side is outside the valid range [3, 5].
    """
    with pytest.raises(ValueError, match="gon_side must be in the range \[3, 5\]"):
        solution(2)
    with pytest.raises(ValueError, match="gon_side must be in the range \[3, 5\]"):
        solution(6)

def test_generate_gon_ring_edge_case_length():
    """
    Test generate_gon_ring with minimal valid input (gon_side=3) to check ring length calculation.
    This ensures the logic handles the initial setup correctly.
    """
    # FIX: Test the minimum valid gon_side (3) with a known permutation.
    perm = [4, 2, 3, 5, 1, 6]
    expected = [4, 2, 3, 5, 3, 1, 6, 1, 2]
    assert generate_gon_ring(3, perm) == expected

def test_generate_gon_ring_edge_case_length_5():
    """
    Test generate_gon_ring with gon_side=5 to check the logic path for larger rings.
    This ensures the logic handles the initial setup correctly.
    """
    # FIX: Test gon_side=5 with a known permutation.
    perm = [6, 5, 4, 3, 2, 1, 7, 8, 9, 10]
    expected = [6, 5, 4, 3, 4, 2, 1, 2, 7, 8, 7, 9, 10, 9, 5]
    assert generate_gon_ring(5, perm) == expected

def test_is_magic_gon_true_cases():
    """
    Test is_magic_gon with all known True cases derived from the problem description.
    """
    # Test case 1: Known True case
    assert is_magic_gon([4, 2, 3, 5, 3, 1, 6, 1, 2]) is True
    # Test case 2: Known True case
    assert is_magic_gon([4, 3, 2, 6, 2, 1, 5, 1, 3]) is True
    # Test case 3: Known True case
    assert is_magic_gon([2, 3, 5, 4, 5, 1, 6, 1, 3]) is True

def test_is_magic_gon_false_case():
    """
    Test is_magic_gon with a known False case to ensure correct failure path.
    """
    # Test case: Known False case
    assert is_magic_gon([1, 2, 3, 4, 5, 6, 7, 8, 9]) is False