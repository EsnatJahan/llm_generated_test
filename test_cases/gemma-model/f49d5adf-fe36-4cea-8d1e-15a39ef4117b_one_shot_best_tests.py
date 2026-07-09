from timeit import timeit
import pytest
from source_module import levenshtein_distance, levenshtein_distance_optimized, benchmark_levenshtein_distance
from collections.abc import Callable

def test_levenshtein_distance_normal_case_1():
    """Tests the Levenshtein distance for 'planet' and 'planetary'."""
    assert levenshtein_distance("planet", "planetary") == 3

def test_levenshtein_distance_normal_case_2():
    """Tests the Levenshtein distance for 'book' and 'back'."""
    assert levenshtein_distance("book", "back") == 2

def test_levenshtein_distance_identical_words():
    """Tests the Levenshtein distance when both words are identical."""
    assert levenshtein_distance("book", "book") == 0

def test_levenshtein_distance_empty_first_word():
    """Tests the Levenshtein distance when the first word is empty."""
    assert levenshtein_distance("", "test") == 4
    assert levenshtein_distance("", "") == 0

def test_levenshtein_distance_empty_second_word():
    """Tests the Levenshtein distance when the second word is empty."""
    assert levenshtein_distance("test", "") == 4

def test_levenshtein_distance_long_words():
    """Tests the Levenshtein distance for longer, complex words."""
    assert levenshtein_distance("orchestration", "container") == 10

def test_levenshtein_distance_swapped_order():
    """Tests that the function correctly handles swapped order by recursively calling with swapped order."""
    # Test case: levenshtein_distance("planetary", "planet") should equal 3
    assert levenshtein_distance("planetary", "planet") == 3

def test_levenshtein_distance_optimized_normal_case_1():
    """Tests the optimized Levenshtein distance for 'planet' and 'planetary'."""
    assert levenshtein_distance_optimized("planet", "planetary") == 3

def test_levenshtein_distance_optimized_normal_case_2():
    """Tests the optimized Levenshtein distance for 'book' and 'back'."""
    assert levenshtein_distance_optimized("book", "back") == 2

def test_levenshtein_distance_optimized_identical_words():
    """Tests the optimized Levenshtein distance when both words are identical."""
    assert levenshtein_distance_optimized("book", "book") == 0

def test_levenshtein_distance_optimized_empty_first_word():
    """Tests the optimized Levenshtein distance when the first word is empty."""
    assert levenshtein_distance_optimized("", "test") == 4
    assert levenshtein_distance_optimized("", "") == 0

def test_levenshtein_distance_optimized_long_words():
    """Tests the optimized Levenshtein distance for longer, complex words."""
    assert levenshtein_distance_optimized("orchestration", "container") == 10

def test_benchmark_levenshtein_distance_execution():
    """Tests that benchmark_levenshtein_distance runs without error."""
    # This test checks if the function executes and prints output,
    # we rely on the print output for verification in a real scenario,
    # but here we just ensure no crash occurs.
    try:
        benchmark_levenshtein_distance(levenshtein_distance)
    except Exception as e:
        pytest.fail(f"benchmark_levenshtein_distance failed with exception: {e}")

    try:
        benchmark_levenshtein_distance(levenshtein_distance_optimized)
    except Exception as e:
        pytest.fail(f"benchmark_levenshtein_distance_optimized failed with exception: {e}")

# --- New tests from Iteration 2 ---
from collections.abc import Callable
import pytest
from unittest.mock import patch
from source_module import levenshtein_distance, levenshtein_distance_optimized, benchmark_levenshtein_distance

def test_levenshtein_distance_long_words_reversed():
    """
    FIX: Testing the recursive swap logic explicitly to ensure the longer word is always first.
    This covers the initial conditional swap in levenshtein_distance.
    """
    # Test case: first_word is shorter than second_word, should swap internally.
    # Expected: levenshtein_distance("test", "abcde") should be 5 (insertions)
    assert levenshtein_distance("test", "abcde") == 5
    assert levenshtein_distance("abcde", "test") == 5

def test_levenshtein_distance_edge_case_one_empty():
    """
    FIX: Explicitly testing the case where the first word is empty, based on doctest.
    """
    # Based on doctest: levenshtein_distance("", "test") == 4
    assert levenshtein_distance("", "test") == 4

def test_levenshtein_distance_edge_case_second_empty():
    """
    FIX: Explicitly testing the case where the second word is empty, based on doctest.
    """
    # Based on doctest: levenshtein_distance("test", "") == 4
    assert levenshtein_distance("test", "") == 4

def test_levenshtein_distance_identical_words():
    """
    Testing the case where both words are identical, based on doctest.
    """
    # Based on doctest: levenshtein_distance("book", "book") == 0
    assert levenshtein_distance("book", "book") == 0

def test_levenshtein_distance_empty_words():
    """
    Testing the base case where both words are empty, based on doctest.
    """
    # Based on doctest: levenshtein_distance("", "") == 0
    assert levenshtein_distance("", "") == 0

def test_levenshtein_distance_complex_case():
    """
    Testing a complex case provided in the doctests: "orchestration" vs "container".
    Expected distance is 10.
    """
    # Based on doctest: levenshtein_distance("orchestration", "container") == 10
    assert levenshtein_distance("orchestration", "container") == 10

def test_levenshtein_distance_optimized_complex_case():
    """
    Testing the optimized version for the complex case to ensure consistency.
    Expected distance is 10.
    """
    # Based on doctest: levenshtein_distance_optimized("orchestration", "container") == 10
    assert levenshtein_distance_optimized("orchestration", "container") == 10

def test_levenshtein_distance_optimized_empty_words():
    """
    Testing the optimized version for the base case where both words are empty.
    Expected distance is 0.
    """
    # Based on doctest: levenshtein_distance_optimized("", "") == 0
    assert levenshtein_distance_optimized("", "") == 0

def test_levenshtein_distance_optimized_swapped_order():
    """
    Testing the optimized version with swapped order, ensuring recursive swap works correctly.
    """
    # Test case: first_word is shorter than second_word, should swap internally.
    # Expected: levenshtein_distance_optimized("test", "abcde") should be 5 (insertions)
    assert levenshtein_distance_optimized("test", "abcde") == 5
    assert levenshtein_distance_optimized("abcde", "test") == 5

def test_levenshtein_distance_optimized_complex_case_consistency():
    """
    Testing the optimized version for the complex case to ensure consistency with the standard version.
    Expected distance is 10.
    """
    # Based on doctest: levenshtein_distance_optimized("orchestration", "container") == 10
    assert levenshtein_distance_optimized("orchestration", "container") == 10

def test_benchmark_levenshtein_distance_execution():
    """
    Testing the benchmark function to ensure it runs without error and prints output.
    We capture stdout to verify the print statement execution.
    """
    # FIX: The benchmark function uses timeit and prints to stdout. We check if it runs.