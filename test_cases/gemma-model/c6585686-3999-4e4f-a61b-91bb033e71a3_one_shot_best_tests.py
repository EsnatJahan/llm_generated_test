import functools
import pytest
from source_module import min_distance_up_bottom

def test_min_distance_up_bottom_example_1():
    """Tests the known example: intention vs execution should yield 5."""
    assert min_distance_up_bottom("intention", "execution") == 5

def test_min_distance_up_bottom_example_2_empty_string():
    """Tests the known example: intention vs "" should yield 9."""
    assert min_distance_up_bottom("intention", "") == 9

def test_min_distance_up_bottom_example_3_both_empty():
    """Tests the known example: "" vs "" should yield 0."""
    assert min_distance_up_bottom("", "") == 0

def test_min_distance_up_bottom_example_4_long_strings():
    """Tests the known example with longer strings: zooicoarchaeologist vs zoologist should yield 10."""
    assert min_distance_up_bottom("zooicoarchaeologist", "zoologist") == 10

def test_min_distance_up_bottom_identical_strings():
    """Tests case where both strings are identical, distance should be 0."""
    assert min_distance_up_bottom("test", "test") == 0

def test_min_distance_up_bottom_one_empty():
    """Tests case where word1 is empty and word2 is not."""
    # Based on logic: min_distance("", "abc") should be 3 (delete a, b, c)
    # len_word1=0, len_word2=3. min_distance(0, 0) -> min(1+min_distance(1,0), 1+min_distance(0,1), 0+min_distance(1,1))
    # min_distance(1,0) -> len_word2 - index2 = 3 - 0 = 3
    # min_distance(0,1) -> len_word1 - index1 = 0 - 0 = 0 (Wait, this logic seems flawed based on the implementation's base cases)
    # Let's trace min_distance("", "abc"):
    # min_distance(0, 0): index1=0, index2=0. word1[0] access fails if we don't check bounds first.
    # The implementation handles bounds:
    # if index1 >= len_word1 (0 >= 0 is True) -> return len_word2 - index2 = 3 - 0 = 3.
    assert min_distance_up_bottom("", "abc") == 3

def test_min_distance_up_bottom_one_empty_reversed():
    """Tests case where word2 is empty and word1 is not (symmetric to previous test)."""
    assert min_distance_up_bottom("abc", "") == 3

def test_min_distance_up_bottom_single_char_difference():
    """Tests a simple case with one character difference."""
    assert min_distance_up_bottom("cat", "cot") == 1

def test_min_distance_up_bottom_single_char_match():
    """Tests a simple case with one character match."""
    assert min_distance_up_bottom("cat", "cat") == 0

def test_min_distance_up_bottom_different_lengths_simple():
    """Tests two different length strings with simple differences."""
    assert min_distance_up_bottom("a", "abc") == 2 # Delete 'b', 'c' or insert 'b', 'c' (or delete 'a' and insert 'a', 'b', 'c')
                                                # Trace: min_distance(0,0) -> min(1+md(1,0), 1+md(0,1), 1+md(1,1))
                                                # md(1,0) -> len_word2 - index2 = 3 - 0 = 3
                                                # md(0,1) -> len_word1 - index1 = 1 - 0 = 1
                                                # md(1,1) -> word1[1] out of bounds (1 >= 1). Returns len_word2 - index2 = 3 - 1 = 2.
                                                # min(1+3, 1+1, 1+2) = min(4, 2, 3) = 2. Correct.
    assert min_distance_up_

# --- New tests from Iteration 2 ---
import functools
import pytest
from unittest.mock import patch
from source_module import min_distance_up_bottom

def test_min_distance_up_bottom_doc_examples():
    """
    Test the specific examples provided in the docstring to ensure correctness.
    This verifies the known correct values.
    """
    assert min_distance_up_bottom("intention", "execution") == 5
    assert min_distance_up_bottom("intention", "") == 9
    assert min_distance_up_bottom("", "") == 0
    assert min_distance_up_bottom("zooicoarchaeologist", "zoologist") == 10

def test_min_distance_up_bottom_identical_strings():
    """
    Test the case where both strings are identical. The distance should be 0.
    """
    assert min_distance_up_bottom("abc", "abc") == 0

def test_min_distance_up_bottom_one_empty_string_word1():
    """
    Test the case where word2 is empty. The distance should be the length of word1.
    Based on doctest: min_distance_up_bottom("intention", "") == 9.
    """
    assert min_distance_up_bottom("intention", "") == 9

def test_min_distance_up_bottom_one_empty_string_word2():
    """
    Test the case where word1 is empty. The distance should be the length of word2.
    This is the symmetric case of the previous test.
    """
    assert min_distance_up_bottom("", "test") == 4
    assert min_distance_up_bottom("", "") == 0

def test_min_distance_up_bottom_different_lengths_simple():
    """
    Test a simple case with different lengths and mismatches.
    word1="a", word2="b". Expected distance is 1 (substitution).
    """
    assert min_distance_up_bottom("a", "b") == 1

def test_min_distance_up_bottom_different_lengths_mismatch():
    """
    Test a case where lengths differ and there is a mismatch at the start.
    word1="ab", word2="a".
    Path 1: delete 'b' from word1 (1) -> compare "a" vs "a" (0) -> Total 1.
    Path 2: delete 'a' from word2 (0) -> compare "ab" vs "" (2) -> Total 2.
    Expected minimum is 1.
    """
    assert min_distance_up_bottom("ab", "a") == 1

def test_min_distance_up_bottom_long_strings_mismatch_at_end():
    """
    Test a longer string comparison where the difference occurs at the end.
    word1="apple", word2="aple". Expected distance is 1 (deletion/insertion).
    """
    assert min_distance_up_bottom("apple", "aple") == 1

def test_min_distance_up_bottom_long_strings_full_mismatch():
    """
    Test a case where the entire strings are different and lengths are equal.
    word1="abcd", word2="efgh". Expected distance is 4 (4 substitutions).
    """
    assert min_distance_up_bottom("abcd", "efgh") == 4

def test_min_distance_up_bottom_complex_case_1():
    """
    Test a complex case derived from the provided example:
    word1="intention", word2="execution" -> 5
    i n t e n t i o n
    e x e c u t i o n
    (i->e: 1, n->x: 1, t->e: 1, e->c: 1, n->u: 1, t->t: 0, i->i: 0, o->o: 0, n->n: 0) -> 5
    """
    assert min_distance_up_bottom("intention", "execution") == 5

def test_min_distance_up_bottom_complex_case_2():
    """
    Test the specific example provided in the docstring involving long strings.
    word1="zooicoarchaeologist", word2="zoologist" -> 10
    """
    assert min_distance_up_bottom("zooicoarchaeologist", "zoologist") == 10