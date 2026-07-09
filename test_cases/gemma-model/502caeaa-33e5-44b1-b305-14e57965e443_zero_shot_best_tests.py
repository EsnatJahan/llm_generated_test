import pytest
from source_module import backtrack, word_break

def test_backtrack_leetcode_success():
    """Tests backtrack with the 'leetcode' example, expecting True."""
    result = backtrack("leetcode", {"leet", "code"}, 0)
    assert result is True

def test_backtrack_applepenapple_success():
    """Tests backtrack with the 'applepenapple' example, expecting True."""
    result = backtrack("applepenapple", {"apple", "pen"}, 0)
    assert result is True

def test_backtrack_catsandog_failure():
    """Tests backtrack with the 'catsandog' example, expecting False."""
    word_dict = {"cats", "dog", "sand", "and", "cat"}
    result = backtrack("catsandog", word_dict, 0)
    assert result is False

def test_backtrack_empty_string_failure():
    """Tests backtrack with an empty input string, expecting True (base case)."""
    word_dict = {"a"}
    # If input_string is "", len is 0. start=0. start == len(input_string) is True. Returns True.
    result = backtrack("", word_dict, 0)
    assert result is True

def test_backtrack_no_words_match():
    """Tests backtrack where no segmentation is possible."""
    input_str = "abc"
    word_dict = {"a", "b"}
    result = backtrack(input_str, word_dict, 0)
    assert result is False

def test_backtrack_single_word_match():
    """Tests backtrack where the entire string is one word."""
    input_str = "word"
    word_dict = {"word"}
    result = backtrack(input_str, word_dict, 0)
    assert result is True

def test_backtrack_overlapping_potential_words():
    """Tests a case where multiple paths exist, ensuring it finds one True path."""
    input_str = "aaaaa"
    word_dict = {"a", "aa", "aaa"}
    result = backtrack(input_str, word_dict, 0)
    assert result is True

def test_backtrack_complex_case_success():
    """Tests a more complex successful segmentation."""
    input_str = "catsanddog"
    word_dict = {"cat", "sand", "dog"}
    result = backtrack(input_str, word_dict, 0)
    assert result is True

def test_backtrack_complex_case_failure():
    """Tests a complex case that should fail."""
    input_str = "catsandog"
    word_dict = {"cat", "sand", "dog"}
    result = backtrack(input_str, word_dict, 0)
    assert result is False

def test_word_break_leetcode_success():
    """Tests word_break with 'leetcode' and {'leet', 'code'}, expecting True."""
    word_dict = {"leet", "code"}
    result = word_break("leetcode", word_dict)
    assert result is True

def test_word_break_applepenapple_success():
    """Tests word_break with 'applepenapple' and {'apple', 'pen'}, expecting True."""
    word_dict = {"apple", "pen"}
    result = word_break("applepenapple", word_dict)
    assert result is True

def test_word_break_catsandog_failure():
    """Tests word_break with 'catsandog' and dictionary, expecting False."""
    word_dict = {"cats", "dog", "sand", "and", "cat"}
    result = word_break("catsandog", word_dict)
    assert result is False

def test_word_break_no_segmentation_possible():
    """Tests word_break where no segmentation is possible."""
    input_str = "abcde"
    word_dict = {"a", "b"}
    result = word_break(input_str, word_dict)
    assert result is False

def test_word_break_empty_string():
    """Tests word_break with an empty input string, expecting True (base case)."""
    word_dict = {"a"}
    result = word_break("", word_dict)
    assert result is True