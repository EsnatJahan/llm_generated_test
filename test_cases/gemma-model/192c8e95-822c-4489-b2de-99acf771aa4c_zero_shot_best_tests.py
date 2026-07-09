from unittest.mock import call
import pytest
from source_module import EditDistance

def test_editdistance_init():
    """Test that the EditDistance object initializes correctly."""
    solver = EditDistance()
    assert solver.word1 == ""
    assert solver.word2 == ""
    assert solver.dp == []

def test_min_dist_top_down_dp_base_cases():
    """Test the base cases for __min_dist_top_down_dp when indices are -1."""
    solver = EditDistance()
    # m = -1, n = 5 -> returns n + 1 = 6
    assert solver._EditDistance__min_dist_top_down_dp(-1, 5) == 6
    # m = 5, n = -1 -> returns m + 1 = 6
    assert solver._EditDistance__min_dist_top_down_dp(5, -1) == 6

def test_min_dist_top_down_dp_match_case():
    """Test __min_dist_top_down_dp when characters match."""
    solver = EditDistance()
    solver.word1 = "a"
    solver.word2 = "a"
    solver.dp = [[-1]] # Initialize DP table structure for testing
    
    # Call with m=1, n=1 (corresponding to word1[0] vs word2[0])
    # Since the implementation uses m and n as indices into word1 and word2 (length-1), 
    # we test the logic based on the provided implementation structure.
    # For word1="a", word2="a", len(word1)=1, len(word2)=1. Call should be (0, 0) if we follow the logic flow.
    
    # Based on the implementation: min_dist_top_down calls with len(word1)-1, len(word2)-1
    # If word1="a", word2="a", call is (0, 0)
    assert solver._EditDistance__min_dist_top_down_dp(0, 0) == 0
    
    solver.word1 = "ab"
    solver.word2 = "ac"
    solver.dp = [[-1, -1], [-1, -1]]
    
    # Test match: word1[1] ('b') != word2[1] ('c') -> should hit else branch
    # Test match: word1[0] ('a') == word2[0] ('a') -> should hit match branch
    # We need to simulate the state where the recursive call hits a match.
    
    # Simulating a match path: word1="a", word2="a". Call (0, 0)
    solver.word1 = "a"
    solver.word2 = "a"
    solver.dp = [[-1]]
    assert solver._EditDistance__min_dist_top_down_dp(0, 0) == 0


def test_min_dist_top_down_dp_mismatch_case():
    """Test __min_dist_top_down_dp when characters mismatch."""
    solver = EditDistance()
    solver.word1 = "a"
    solver.word2 = "b"
    solver.dp = [[-1]]
    
    # Call with m=0, n=0
    # word1[0] ('a') != word2[0] ('b')
    # insert = dp(0, -1) -> returns -1 + 1 = 0
    # delete = dp(-1, 0) -> returns -1 + 1 = 0
    # replace = dp(-1, -1) -> returns -1 + 1 = 0
    # dp[0][0] = 1 + min(0, 0, 0) = 1
    assert solver._EditDistance__min_dist_top_down_dp(0, 0) == 1

def test_min_dist_top_down_dp_complex_case():
    """Test __min_dist_top_down_dp with a slightly longer sequence."""
    solver = EditDistance()
    solver.word1 = "ab"
    solver.word2 = "ac"
    # Initialize DP table large enough for m=1, n=1
    solver.dp = [[-1, -1], [-1, -1]] 
    
    # Call with m=1, n=1
    #

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import EditDistance

def test_min_dist_top_down_base_case_empty_strings():
    """
    Test the base case where both strings are empty, expecting 0 distance.
    This covers the initial state where len(word1) - 1 = -1 and len(word2) - 1 = -1.
    """
    solver = EditDistance()
    result = solver.min_dist_top_down("", "")
    assert result == 0

def test_min_dist_top_down_empty_second_string():
    """
    Test the case where the second string is empty, expecting the length of the first string.
    This covers the doctest: EditDistance().min_dist_top_down("intention", "") == 9.
    """
    solver = EditDistance()
    result = solver.min_dist_top_down("intention", "")
    assert result == 9

def test_min_dist_top_down_mismatch_and_recursion_path():
    """
    Test a case that forces the recursive path where characters mismatch,
    ensuring the 1 + min(insert, delete, replace) logic is correctly applied.
    We use a short string where mismatch occurs.
    """
    solver = EditDistance()
    # "a" vs "b". Expected: 1 (replace)
    result = solver.min_dist_top_down("a", "b")
    assert result == 1

def test_min_dist_top_down_complex_case_from_docs():
    """
    Test the primary example provided in the doctests.
    EditDistance().min_dist_top_down("intention", "execution") == 5.
    """
    solver = EditDistance()
    result = solver.min_dist_top_down("intention", "execution")
    assert result == 5

def test_min_dist_bottom_up_base_case_empty_strings():
    """
    Test the base case where both strings are empty, expecting 0 distance.
    This covers the doctest: EditDistance().min_dist_bottom_up("", "") == 0.
    """
    solver = EditDistance()
    result = solver.min_dist_bottom_up("", "")
    assert result == 0

def test_min_dist_bottom_up_empty_second_string():
    """
    Test the case where the second string is empty, expecting the length of the first string.
    This covers the doctest: EditDistance().min_dist_bottom_up("intention", "") == 9.
    """
    solver = EditDistance()
    result = solver.min_dist_bottom_up("intention", "")
    assert result == 9

def test_min_dist_bottom_up_complex_case_from_docs():
    """
    Test the primary example provided in the doctests.
    EditDistance().min_dist_bottom_up("intention", "execution") == 5.
    """
    solver = EditDistance()
    result = solver.min_dist_bottom_up("intention", "execution")
    assert result == 5

def test_min_dist_bottom_up_mismatch_and_dp_path():
    """
    Test a case that forces the bottom-up DP path where characters mismatch,
    ensuring the 1 + min(insert, delete, replace) logic is correctly applied.
    We use a short string where mismatch occurs.
    """
    solver = EditDistance()
    # "a" vs "b". Expected: 1 (replace)
    result = solver.min_dist_bottom_up("a", "b")
    assert result == 1

def test_min_dist_top_down_mismatch_edge_case():
    """
    Test a case where the first string is longer than the second, forcing boundary checks
    in the top-down recursion (m > n).
    """
    solver = EditDistance()
    # "abc" vs "a". Expected: 2 (delete 'b', delete 'c')
    result = solver.min_dist_top_down("abc", "a")
    assert result == 2