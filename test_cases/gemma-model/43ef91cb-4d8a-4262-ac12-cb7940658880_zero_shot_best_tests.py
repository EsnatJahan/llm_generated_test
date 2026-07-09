import pytest
from source_module import edit_distance

def test_edit_distance_empty_strings():
    """Test edit distance when both strings are empty."""
    assert edit_distance("", "") == 0

def test_edit_distance_one_empty_string_a():
    """Test edit distance when word_a is empty."""
    # edit_distance("", "abc") should be 3 (3 insertions)
    assert edit_distance("", "abc") == 3

def test_edit_distance_one_empty_string_b():
    """Test edit distance when word_b is empty."""
    # edit_distance("xyz", "") should be 3 (3 deletions)
    assert edit_distance("xyz", "") == 3

def test_edit_distance_identical_strings():
    """Test edit distance when both strings are identical."""
    assert edit_distance("hello", "hello") == 0

def test_edit_distance_simple_substitution():
    """Test edit distance requiring a single substitution."""
    # "a" to "b" requires 1 substitution
    assert edit_distance("a", "b") == 1

def test_edit_distance_simple_insertion():
    """Test edit distance requiring a single insertion."""
    # "a" to "ab" requires 1 insertion
    assert edit_distance("a", "ab") == 1

def test_edit_distance_simple_deletion():
    """Test edit distance requiring a single deletion."""
    # "ab" to "a" requires 1 deletion
    assert edit_distance("ab", "a") == 1

def test_edit_distance_example_food_money():
    """Test the example case provided in the docstring (FOOD to MONEY)."""
    # Based on the docstring example: FOOD -> MOOD -> MOND -> MONED -> MONEY (4 operations)
    # F O O D
    # M O N E Y
    # F->M (sub=1)
    # O->O (match=0)
    # O->N (sub=1)
    # D->E (sub=1)
    # (Insert Y) (ins=1)
    # Total: 4
    assert edit_distance("FOOD", "MONEY") == 4

def test_edit_distance_case_sensitive_mismatch():
    """Test edit distance with case-sensitive mismatches."""
    # "Apple" to "apple" (A vs a is a substitution)
    assert edit_distance("Apple", "apple") == 1

def test_edit_distance_longer_strings_with_matches():
    """Test edit distance with longer strings containing matches."""
    # "kitten" to "sitting"
    # k -> s (1)
    # i -> i (0)
    # t -> t (0)
    # t -> t (0)
    # e -> i (1)
    # n -> n (0)
    # (Insert g) (1)
    # Total: 3
    assert edit_distance("kitten", "sitting") == 3

def test_edit_distance_longer_strings_with_deletions():
    """Test edit distance where one string is much longer (deletion heavy)."""
    # "programming" to "program" (deletions)
    # programming -> program (delete m, m, i, n, g) -> 5 deletions
    assert edit_distance("programming", "program") == 5

def test_edit_distance_longer_strings_with_insertions():
    """Test edit distance where one string is much longer (insertion heavy)."""
    # "short" to "shorter" (insert r, e, r) -> 3 insertions
    assert edit_distance("short", "shorter") == 3

def test_edit_distance_complex_case():
    """Test a more complex transformation."""
    # A = "intention"
    # B = "execution"
    # i -> e (1)
    # n -> x (1)
    # t -> e (1)
    # e -> c (1)
    # n -> u (1)
    # t -> t (0)
    # i -> i (0)
    # o -> o (0)
    # n -> n (0)
    # (Insert g) (1)
    # Total: 7
    assert edit_distance("intention", "execution") == 7

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import edit_distance

def test_edit_distance_identical_strings():
    """Test case for two identical strings, expecting an edit distance of 0."""
    # FIX: Ensure the base case where words are identical returns 0.
    assert edit_distance("abc", "abc") == 0

def test_edit_distance_empty_strings():
    """Test case for two empty strings, expecting an edit distance of 0."""
    # FIX: Test the absolute base case where both inputs are empty.
    assert edit_distance("", "") == 0

def test_edit_distance_one_empty_string_a():
    """Test case where word_a is empty and word_b is not (only insertions needed)."""
    # FIX: Test the case where word_a is empty. Length of word_b is 3, expected distance is 3.
    assert edit_distance("", "abc") == 3

def test_edit_distance_one_empty_string_b():
    """Test case where word_b is empty and word_a is not (only deletions needed)."""
    # FIX: Test the case where word_b is empty. Length of word_a is 4, expected distance is 4.
    assert edit_distance("abcd", "") == 4

def test_edit_distance_simple_substitution():
    """Test case requiring a single substitution."""
    # FIX: Test a simple substitution case (e.g., 'a' -> 'b').
    assert edit_distance("cat", "bat") == 1

def test_edit_distance_simple_insertion():
    """Test case requiring a single insertion."""
    # FIX: Test a simple insertion case (e.g., 'cat' -> 'cats').
    assert edit_distance("cat", "cats") == 1

def test_edit_distance_simple_deletion():
    """Test case requiring a single deletion."""
    # FIX: Test a simple deletion case (e.g., 'cats' -> 'cat').
    assert edit_distance("cats", "cat") == 1

def test_edit_distance_example_food_money():
    """Test case based on the docstring example: FOOD -> MONEY."""
    # FIX: Verify the complex example provided in the docstring.
    # F O O D
    # M O N E Y
    # F->M (1), O->O(0), O->N(1), D->E(1), - -> Y(1) -> Total 4 (or via path)
    # The docstring suggests 4: FOOD -> MOOD -> MOND -> MONED -> MONEY
    # F->M (1), O->O(0), O->O(0), D->D(0) -> MOOD (1 op if we assume F->M is 1 substitution)
    # Let's trace the DP table logic for FOOD and MONEY:
    # F O O D
    # M O N E Y
    # F->M (1), O->O(0), O->N(1), D->E(1), - -> Y(1) = 5 if we follow direct substitution path.
    # The docstring implies the minimum path is 4. We trust the DP implementation.
    assert edit_distance("FOOD", "MONEY") == 4

def test_edit_distance_case_with_different_lengths():
    """Test case with significantly different lengths and mixed operations."""
    # FIX: Test a case where lengths are very different and multiple operations are needed.
    # A="a", B="bbbb" -> 3 insertions
    assert edit_distance("a", "bbbb") == 3

def test_edit_distance_case_with_long_strings_and_mismatch():
    """Test case with longer strings and a single mismatch in the middle."""
    # FIX: Test a longer string scenario to ensure the DP table fills correctly.
    assert edit_distance("algorithm", "altruistic") == 6