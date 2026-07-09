import pytest
from source_module import damerau_levenshtein_distance

def test_damerau_levenshtein_distance_basic_transposition():
    """Tests the transposition case: 'cat' to 'cut' should be 1."""
    assert damerau_levenshtein_distance("cat", "cut") == 1

def test_damerau_levenshtein_distance_classic_edit_distance():
    """Tests a standard substitution/insertion/deletion case: 'kitten' to 'sitting' should be 3."""
    assert damerau_levenshtein_distance("kitten", "sitting") == 3

def test_damerau_levenshtein_distance_simple_difference():
    """Tests a simple difference case: 'hello' to 'world' should be 4."""
    assert damerau_levenshtein_distance("hello", "world") == 4

def test_damerau_levenshtein_distance_transposition_case_2():
    """Tests another transposition case: 'book' to 'back' should be 2."""
    assert damerau_levenshtein_distance("book", "back") == 2

def test_damerau_levenshtein_distance_longer_strings():
    """Tests a slightly longer string comparison: 'container' to 'containment' should be 3."""
    assert damerau_levenshtein_distance("container", "containment") == 3

def test_damerau_levenshtein_distance_identical_strings():
    """Tests when both strings are identical, distance should be 0."""
    assert damerau_levenshtein_distance("test", "test") == 0

def test_damerau_levenshtein_distance_empty_first_string():
    """Tests distance when the first string is empty."""
    # Distance between "" and "abc" should be 3 (3 insertions)
    assert damerau_levenshtein_distance("", "abc") == 3

def test_damerau_levenshtein_distance_empty_second_string():
    """Tests distance when the second string is empty."""
    # Distance between "abc" and "" should be 3 (3 deletions)
    assert damerau_levenshtein_distance("abc", "") == 3

def test_damerau_levenshtein_distance_both_empty():
    """Tests distance when both strings are empty, distance should be 0."""
    assert damerau_levenshtein_distance("", "") == 0

def test_damerau_levenshtein_distance_one_char_difference():
    """Tests a case with a single substitution: 'a' to 'b'."""
    assert damerau_levenshtein_distance("a", "b") == 1

def test_damerau_levenshtein_distance_one_char_insertion():
    """Tests a case with a single insertion: 'a' to 'ab'."""
    assert damerau_levenshtein_distance("a", "ab") == 1

def test_damerau_levenshtein_distance_one_char_deletion():
    """Tests a case with a single deletion: 'ab' to 'a'."""
    assert damerau_levenshtein_distance("ab", "a") == 1

def test_damerau_levenshtein_distance_complex_case():
    """Tests a more complex scenario involving multiple operations."""
    # Example: "abc" to "acb" (transposition) -> 1
    assert damerau_levenshtein_distance("abc", "acb") == 1