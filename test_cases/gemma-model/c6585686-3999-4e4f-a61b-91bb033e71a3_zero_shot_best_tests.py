import functools
import pytest
from source_module import min_distance_up_bottom

def test_min_distance_intention_execution():
    """Test case based on the doctest for 'intention' and 'execution'."""
    assert min_distance_up_bottom("intention", "execution") == 5

def test_min_distance_intention_empty():
    """Test case based on the doctest for 'intention' and an empty string."""
    assert min_distance_up_bottom("intention", "") == 9

def test_min_distance_empty_empty():
    """Test case based on the doctest for two empty strings."""
    assert min_distance_up_bottom("", "") == 0

def test_min_distance_long_words():
    """Test case based on the doctest for longer, complex words."""
    assert min_distance_up_bottom("zooicoarchaeologist", "zoologist") == 10

def test_min_distance_identical_strings():
    """Test case where both strings are identical."""
    assert min_distance_up_bottom("test", "test") == 0

def test_min_distance_one_empty_string_word1():
    """Test case where word1 is empty and word2 is not."""
    # Expected: len("word2")
    assert min_distance_up_bottom("", "abc") == 3
    assert min_distance_up_bottom("", "a") == 1

def test_min_distance_one_empty_string_word2():
    """Test case where word2 is empty and word1 is not."""
    # Expected: len("word1")
    assert min_distance_up_bottom("abc", "") == 3
    assert min_distance_up_bottom("a", "") == 1

def test_min_distance_single_character_difference():
    """Test case with a single substitution required."""
    assert min_distance_up_bottom("a", "b") == 1

def test_min_distance_single_character_match():
    """Test case with a single match."""
    assert min_distance_up_bottom("a", "a") == 0

def test_min_distance_simple_insertion_deletion():
    """Test case simulating simple edit distance scenarios (insertion/deletion)."""
    # "a" to "ab" (1 insertion)
    assert min_distance_up_bottom("a", "ab") == 1
    # "ab" to "a" (1 deletion)
    assert min_distance_up_bottom("ab", "a") == 1
    # "a" to "b" (1 substitution)
    assert min_distance_up_bottom("a", "b") == 1

def test_min_distance_longer_difference():
    """Test case with a longer difference requiring multiple operations."""
    # "abc" to "axc" (1 substitution)
    assert min_distance_up_bottom("abc", "axc") == 1
    # "abc" to "xyz" (3 substitutions)
    assert min_distance_up_bottom("abc", "xyz") == 3