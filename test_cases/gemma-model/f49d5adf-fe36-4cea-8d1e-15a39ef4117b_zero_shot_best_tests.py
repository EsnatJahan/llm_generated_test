from unittest.mock import call
from timeit import timeit
import pytest
from source_module import levenshtein_distance, levenshtein_distance_optimized, benchmark_levenshtein_distance
from collections.abc import Callable

def test_levenshtein_distance_normal_case():
    """Tests the standard case where one word is a prefix of the other."""
    assert levenshtein_distance("planet", "planetary") == 3

def test_levenshtein_distance_empty_first_word():
    """Tests the case where the first word is empty."""
    assert levenshtein_distance("", "test") == 4

def test_levenshtein_distance_substitution_case():
    """Tests a case involving substitutions."""
    assert levenshtein_distance("book", "back") == 2

def test_levenshtein_distance_identical_words():
    """Tests the case where both words are identical."""
    assert levenshtein_distance("book", "book") == 0

def test_levenshtein_distance_empty_second_word():
    """Tests the case where the second word is empty."""
    assert levenshtein_distance("test", "") == 4

def test_levenshtein_distance_both_empty():
    """Tests the edge case where both words are empty."""
    assert levenshtein_distance("", "") == 0

def test_levenshtein_distance_long_words():
    """Tests a case with longer, complex words."""
    assert levenshtein_distance("orchestration", "container") == 10

def test_levenshtein_distance_swapped_order():
    """Tests the recursive call where the first word is shorter than the second."""
    # Test case: levenshtein_distance("test", "") == 4 is covered above.
    # Test the recursive behavior: levenshtein_distance("a", "abc") should be 2
    assert levenshtein_distance("a", "abc") == 2

def test_levenshtein_distance_swapped_order_reverse():
    """Tests the recursive call where the first word is shorter than the second (reversed)."""
    # Test case: levenshtein_distance("planetary", "planet") should be 3
    assert levenshtein_distance("planetary", "planet") == 3

def test_levenshtein_distance_optimized_normal_case():
    """Tests the optimized version with a standard case."""
    assert levenshtein_distance_optimized("planet", "planetary") == 3

def test_levenshtein_distance_optimized_empty_first_word():
    """Tests the optimized version with an empty first word."""
    assert levenshtein_distance_optimized("", "test") == 4

def test_levenshtein_distance_optimized_substitution_case():
    """Tests the optimized version with a substitution case."""
    assert levenshtein_distance_optimized("book", "back") == 2

def test_levenshtein_distance_optimized_identical_words():
    """Tests the optimized version with identical words."""
    assert levenshtein_distance_optimized("book", "book") == 0

def test_levenshtein_distance_optimized_empty_second_word():
    """Tests the optimized version with an empty second word."""
    assert levenshtein_distance_optimized("test", "") == 4

def test_levenshtein_distance_optimized_both_empty():
    """Tests the optimized version with both words empty."""
    assert levenshtein_distance_optimized("", "") == 0

def test_levenshtein_distance_optimized_long_words():
    """Tests the optimized version with long words."""
    assert levenshtein_distance_optimized("orchestration", "container") == 10

def test_benchmark_levenshtein_distance_timing():
    """Tests that benchmark_levenshtein_distance runs without error and prints output."""
    # We check that it runs and doesn't crash. We cannot easily assert the printed output
    # without capturing stdout, but we ensure the function executes successfully.
    try:
        benchmark_levenshtein_distance(levenshtein_distance)
    except Exception as e:
        pytest.fail(f"benchmark_levenshtein_distance failed with an exception: {e}")
    
    try:
        benchmark_levenshtein_distance(levenshtein_distance_optimized)
    except Exception as e:
        pytest.fail(f"benchmark_levenshtein_distance failed with an exception: {e}")

# --- New tests from Iteration 2 ---
from unittest.mock import call
from timeit import timeit
from collections.abc import Callable
import pytest
from unittest.mock import patch
from source_module import levenshtein_distance, levenshtein_distance_optimized, benchmark_levenshtein_distance

def test_levenshtein_distance_long_words_reversed():
    """
    FIX: Adding a test case to explicitly test the initial swap logic in levenshtein_distance
    where the longer word is automatically swapped to ensure correctness when the first_word is shorter.
    """
    # Test case: first_word is shorter than second_word, ensuring recursive call handles the swap.
    # Expected: levenshtein_distance("container", "orchestration") should be 10
    assert levenshtein_distance("container", "orchestration") == 10

def test_levenshtein_distance_swapped_order_explicit():
    """
    FIX: Explicitly testing the initial length check logic in levenshtein_distance where the first word is shorter.
    This covers the branch: if len(first_word) < len(second_word): return levenshtein_distance(second_word, first_word)
    """
    # Test case: first_word="book" (4), second_word="back" (4). Lengths are equal, but testing the swap logic path.
    # Let's use a clear shorter/longer case.
    # Test: first_word="a", second_word="abc" -> should call levenshtein_distance("abc", "a")
    assert levenshtein_distance("a", "abc") == 2

def test_levenshtein_distance_edge_case_one_empty():
    """
    FIX: Testing the boundary condition where only one word is empty, specifically testing the path where the first word is non-empty.
    This covers the branch: if len(second_word) == 0: return len(first_word)
    """
    # Test case: first_word="test", second_word=""
    assert levenshtein_distance("test", "") == 4

def test_levenshtein_distance_edge_case_second_empty():
    """
    FIX: Testing the boundary condition where only the second word is empty.
    This covers the branch: if len(second_word) == 0: return len(first_word)
    """
    # Test case: first_word="", second_word="test"
    assert levenshtein_distance("", "test") == 4

def test_levenshtein_distance_both_empty_recheck():
    """
    FIX: Reconfirming the base case where both words are empty.
    This covers the base case: levenshtein_distance("", "") == 0
    """
    assert levenshtein_distance("", "") == 0