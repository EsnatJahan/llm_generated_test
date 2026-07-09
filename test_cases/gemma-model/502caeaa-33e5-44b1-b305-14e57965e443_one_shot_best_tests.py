import pytest
from source_module import backtrack, word_break


def test_backtrack_leetcode_success():
    """Tests backtrack function for the 'leetcode' example which should return True."""
    result = backtrack("leetcode", {"leet", "code"}, 0)
    assert result is True

def test_backtrack_applepenapple_success():
    """Tests backtrack function for the 'applepenapple' example which should return True."""
    result = backtrack("applepenapple", {"apple", "pen"}, 0)
    assert result is True

def test_backtrack_catsandog_failure():
    """Tests backtrack function for the 'catsandog' example which should return False."""
    result = backtrack("catsandog", {"cats", "dog", "sand", "and", "cat"}, 0)
    assert result is False

def test_backtrack_empty_string():
    """Tests backtrack with an empty input string. Should return True (base case start == len(input_string))."""
    # If input_string is "", len is 0. start=0. Base case (0 == 0) returns True.
    result = backtrack("", {"a", "b"}, 0)
    assert result is True

def test_backtrack_no_words_match():
    """Tests backtrack where no segmentation is possible."""
    result = backtrack("abc", {"a", "b"}, 0)
    assert result is False

def test_backtrack_word_at_start_only():
    """Tests case where the entire string is a single word."""
    result = backtrack("word", {"word"}, 0)
    assert result is True

def test_backtrack_word_at_start_only_failure():
    """Tests case where the entire string is not a word."""
    result = backtrack("word", {"other"}, 0)
    assert result is False

def test_backtrack_overlapping_possibilities():
    """Tests a case where multiple paths exist, ensuring it finds one True path."""
    # String: "aaaaa", Dict: {"a", "aa"}
    # Should be True (e.g., "aa" + "aa" + "a")
    result = backtrack("aaaaa", {"a", "aa"}, 0)
    assert result is True

def test_word_break_leetcode_success():
    """Tests word_break function for the 'leetcode' example."""
    result = word_break("leetcode", {"leet", "code"})
    assert result is True

def test_word_break_applepenapple_success():
    """Tests word_break function for the 'applepenapple' example."""
    result = word_break("applepenapple", {"apple", "pen"})
    assert result is True

def test_word_break_catsandog_failure():
    """Tests word_break function for the 'catsandog' example."""
    result = word_break("catsandog", {"cats", "dog", "sand", "and", "cat"})
    assert result is False

def test_word_break_no_segmentation_possible():
    """Tests word_break where no segmentation is possible."""
    result = word_break("abcdef", {"abc", "defg"})
    assert result is False

def test_word_break_empty_string():
    """Tests word_break with an empty input string. Should return True (vacuously true segmentation)."""
    result = word_break("", {"a", "b"})
    assert result is True

def test_word_break_empty_dictionary():
    """Tests word_break with an empty dictionary for a non-empty string."""
    result = word_break("abc", set())
    assert result is False