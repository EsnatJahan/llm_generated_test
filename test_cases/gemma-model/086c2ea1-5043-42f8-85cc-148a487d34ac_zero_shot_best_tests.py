import pytest
from source_module import damerau_levenshtein_distance

def test_damerau_levenshtein_basic_transposition():
    """Tests the transposition case: 'cat' to 'cut' should be 1."""
    assert damerau_levenshtein_distance("cat", "cut") == 1

def test_damerau_levenshtein_classic_edit_distance():
    """Tests a classic substitution/insertion/deletion case: 'kitten' to 'sitting' should be 3."""
    assert damerau_levenshtein_distance("kitten", "sitting") == 3

def test_damerau_levenshtein_simple_difference():
    """Tests a simple difference case: 'hello' to 'world' should be 4."""
    assert damerau_levenshtein_distance("hello", "world") == 4

def test_damerau_levenshtein_transposition_case_2():
    """Tests another transposition case: 'book' to 'back' should be 2."""
    assert damerau_levenshtein_distance("book", "back") == 2

def test_damerau_levenshtein_longer_strings():
    """Tests a slightly longer string comparison: 'container' to 'containment' should be 3."""
    assert damerau_levenshtein_distance("container", "containment") == 3

def test_damerau_levenshtein_identical_strings():
    """Tests the case where strings are identical, distance should be 0."""
    assert damerau_levenshtein_distance("test", "test") == 0

def test_damerau_levenshtein_empty_first_string():
    """Tests distance when the first string is empty."""
    # Distance between "" and "abc" should be 3 (3 insertions)
    assert damerau_levenshtein_distance("", "abc") == 3

def test_damerau_levenshtein_empty_second_string():
    """Tests distance when the second string is empty."""
    # Distance between "abc" and "" should be 3 (3 deletions)
    assert damerau_levenshtein_distance("abc", "") == 3

def test_damerau_levenshtein_both_empty_strings():
    """Tests distance when both strings are empty."""
    assert damerau_levenshtein_distance("", "") == 0

def test_damerau_levenshtein_one_char_difference():
    """Tests a single substitution difference."""
    assert damerau_levenshtein_distance("a", "b") == 1

def test_damerau_levenshtein_one_char_insertion():
    """Tests a single insertion difference."""
    assert damerau_levenshtein_distance("a", "ab") == 1

def test_damerau_levenshtein_one_char_deletion():
    """Tests a single deletion difference."""
    assert damerau_levenshtein_distance("ab", "a") == 1

def test_damerau_levenshtein_transposition_with_length_difference():
    """Tests a transposition where lengths differ slightly."""
    # "ab" vs "ba" should be 1 (transposition)
    assert damerau_levenshtein_distance("ab", "ba") == 1

def test_damerau_levenshtein_complex_case():
    """Tests a more complex scenario to ensure DP logic holds."""
    # "abc" to "acb" (transposition of 'b' and 'c') should be 1
    assert damerau_levenshtein_distance("abc", "acb") == 1