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
    """Test the base cases for __min_dist_top_down_dp."""
    solver = EditDistance()
    # m = -1 (word1 exhausted), n = 3 (word2 remaining) -> should be n + 1 = 4
    assert solver._EditDistance__min_dist_top_down_dp(-1, 3) == 4
    # m = 3 (word1 remaining), n = -1 (word2 exhausted) -> should be m + 1 = 4
    assert solver._EditDistance__min_dist_top_down_dp(3, -1) == 4

def test_min_dist_top_down_dp_match_case():
    """Test __min_dist_top_down_dp when characters match."""
    solver = EditDistance()
    # Setup for a simple match: word1="a", word2="a"
    solver.word1 = "a"
    solver.word2 = "a"
    solver.dp = [[-1] for _ in range(1)]
    
    # Call for m=0, n=0 (last characters match)
    # Since the implementation uses m and n as indices into word1 and word2 respectively, 
    # we test the logic path where word1[m] == word2[n]
    # If we call with m=0, n=0, it should look at dp[-1][-1] which is handled by base cases if we trace carefully.
    # However, the recursive call structure implies m and n are 0-indexed lengths or indices.
    # Given the implementation uses len(word1) - 1 and len(word2) - 1 initially, 
    # let's test a scenario where the recursion hits a match.
    
    # Test case where m=0, n=0 (if we assume the initial call setup leads here)
    # If word1[0] == word2[0], it should return the result from (m-1, n-1)
    solver.word1 = "a"
    solver.word2 = "a"
    solver.dp = [[-1, -1]] # Initialize dp structure for size 1x1
    
    # We need to simulate the call that leads to a match.
    # Since the public method handles setup, we test the internal logic path based on the provided structure.
    # Let's test a known path: m=1, n=1 where word1[0] == word2[0]
    solver.word1 = "ab"
    solver.word2 = "ac"
    solver.dp = [[-1, -1], [-1, -1]]
    
    # Manually setting up state for a match at the end:
    # If we call __min_dist_top_down_dp(1, 1) where word1[1] == word2[1] (assuming 1-based indexing for m, n in recursion)
    # The provided code uses m and n as indices into word1 and word2, and checks word1[m] == word2[n].
    # If word1="ab", word2="ac". m=1, n=1. word1[1]='b', word2[1]='c'. They don't match.
    
    # Let's test a case where they DO match: word1="a", word2="a". Call (0, 0)
    solver.word1 = "a"
    solver.word2 = "a"
    solver.dp = [[-1]]
    result = solver._EditDistance__min_dist_top_down_dp(0, 0)
    assert result == 0
    assert solver.dp[0][0] == 0


def test_min_dist_top_down_standard_case_1():
    """Test min_dist_top_down with known example 1: intention vs execution."""
    solver = EditDistance()
    result = solver.min_dist_top_down("intention", "execution")
    assert result == 5

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import EditDistance

def test_min_dist_top_down_base_cases_empty():
    """
    Test the base case where both strings are empty, expecting 0 distance.
    This covers the initial state where word1="" and word2="".
    """
    solver = EditDistance()
    result = solver.min_dist_top_down("", "")
    assert result == 0

def test_min_dist_top_down_word1_empty():
    """
    Test the case where the first string (word1) is empty, expecting len(word2) insertions.
    This covers the doctest: EditDistance().min_dist_top_down("intention", "") -> 9
    """
    solver = EditDistance()
    word2 = "execution"  # Length 9
    result = solver.min_dist_top_down("", word2)
    assert result == 9

def test_min_dist_top_down_word2_empty():
    """
    Test the case where the second string (word2) is empty, expecting len(word1) deletions.
    This covers the doctest: EditDistance().min_dist_top_down("intention", "") -> 9
    """
    solver = EditDistance()
    word1 = "intention"  # Length 9
    result = solver.min_dist_top_down(word1, "")
    assert result == 9

def test_min_dist_top_down_standard_case():
    """
    Test the standard case provided in the doctest: "intention" vs "execution" should yield 5.
    This ensures the recursive logic handles mismatches and matches correctly.
    """
    solver = EditDistance()
    word1 = "intention"
    word2 = "execution"
    result = solver.min_dist_top_down(word1, word2)
    assert result == 5

def test_min_dist_top_down_mismatch_and_operations():
    """
    Test a simple case to ensure the recursive step (1 + min(insert, delete, replace)) is correctly calculated.
    Test: "a" vs "b" (Expected: 1 replacement)
    """
    solver = EditDistance()
    word1 = "a"
    word2 = "b"
    result = solver.min_dist_top_down(word1, word2)
    assert result == 1

def test_min_dist_top_down_single_char_difference():
    """
    Test a case where only one operation (insertion/deletion) is optimal.
    Test: "a" vs "ab" (Expected: 1 insertion)
    """
    solver = EditDistance()
    word1 = "a"
    word2 = "ab"
    result = solver.min_dist_top_down(word1, word2)
    assert result == 1

def test_min_dist_bottom_up_base_cases_empty():
    """
    Test the base case where both strings are empty, expecting 0 distance.
    This covers the initial state where m=0, n=0 in the bottom-up DP table.
    """
    solver = EditDistance()
    result = solver.min_dist_bottom_up("", "")
    assert result == 0

def test_min_dist_bottom_up_word1_empty():
    """
    Test the case where the first string (word1) is empty, expecting len(word2) insertions.
    This covers the doctest: EditDistance().min_dist_bottom_up("intention", "") -> 9
    """
    solver = EditDistance()
    word2 = "execution"  # Length 9
    result = solver.min_dist_bottom_up("", word2)
    assert result == 9

def test_min_dist_bottom_up_word2_empty():
    """
    Test the case where the second string (word2) is empty, expecting len(word1) deletions.
    This covers the doctest: EditDistance().min_dist_bottom_up("intention", "") -> 9
    """
    solver = EditDistance()
    word1 = "intention"  # Length 9
    result = solver.min_dist_bottom_up(word1, "")
    assert result == 9