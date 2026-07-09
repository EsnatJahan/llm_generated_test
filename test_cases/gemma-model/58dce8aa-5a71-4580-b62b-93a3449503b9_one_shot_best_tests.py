import pytest
from source_module import word_break

def test_word_break_example_case():
    """Tests the example case: word="leetcode", word_dict=["leet", "code"] should return True."""
    word = "leetcode"
    word_dict = {"leet", "code"}
    assert word_break(word, word_dict) is True

def test_word_break_simple_case():
    """Tests a simple segmentation case: word="applepen", word_dict=["apple", "pen"] should return True."""
    word = "applepen"
    word_dict = {"apple", "pen"}
    assert word_break(word, word_dict) is True

def test_word_break_no_solution():
    """Tests a case where the word cannot be segmented: word="abc", word_dict=["a", "bc"] should return False."""
    word = "abc"
    word_dict = {"a", "bc"}
    assert word_break(word, word_dict) is False

def test_word_break_no_solution_different_dict():
    """Tests a case where no dictionary words match: word="abcd", word_dict=["a", "b"] should return False."""
    word = "abcd"
    word_dict = {"a", "b"}
    assert word_break(word, word_dict) is False

def test_word_break_empty_word():
    """Tests the edge case of an empty input word. Based on DP initialization, this should be True."""
    word = ""
    word_dict = {"a", "b"}
    # dp_array size is 1. dp_array[0] = True. Returns dp_array[-1] which is dp_array[0].
    assert word_break(word, word_dict) is True

def test_word_break_word_in_dict():
    """Tests the case where the entire word is in the dictionary: word="hello", word_dict=["hello"] should return True."""
    word = "hello"
    word_dict = {"hello"}
    assert word_break(word, word_dict) is True

def test_word_break_word_not_in_dict():
    """Tests the case where the word is not in the dictionary: word="hello", word_dict=["world"] should return False."""
    word = "hello"
    word_dict = {"world"}
    assert word_break(word, word_dict) is False

def test_word_break_overlapping_possibilities():
    """Tests a case with overlapping potential segments: word="aaaa", word_dict=["a", "aa"] should return True."""
    word = "aaaa"
    word_dict = {"a", "aa"}
    # Segmentation: "aa" + "aa" or "a" + "a" + "a" + "a"
    assert word_break(word, word_dict) is True

def test_word_break_complex_case():
    """Tests a more complex segmentation scenario."""
    word = "catsanddog"
    word_dict = {"cat", "cats", "and", "sand", "dog"}
    # Possible segmentation: "cats" + "and" + "dog" or "cat" + "sand" + "dog"
    assert word_break(word, word_dict) is True

def test_word_break_case_with_long_word():
    """Tests a case involving a long word segment."""
    word = "programmingisfun"
    word_dict = {"program", "ming", "is", "fun"}
    # Segmentation: "program" + "ming" + "is" + "fun"
    assert word_break(word, word_dict) is True

def test_word_break_case_with_no_valid_split():
    """Tests a case designed to fail segmentation."""
    word = "abcdef"
    word_dict = {"ab", "cd"}
    assert word_break(word, word_dict) is False

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import word_break

def test_word_break_example_case():
    """
    Test the example case provided in the docstring: word = "leetcode", dict = ["leet", "code"].
    Expected result: True ("leet code").
    """
    word = "leetcode"
    word_dict = {"leet", "code"}
    assert word_break(word, word_dict) is True

def test_word_break_simple_case():
    """
    Test a simple case where the word can be segmented.
    word = "abc", dict = ["a", "bc"].
    Expected result: True ("a bc").
    """
    word = "abc"
    word_dict = {"a", "bc"}
    assert word_break(word, word_dict) is True

def test_word_break_no_solution():
    """
    Test a case where the word cannot be segmented.
    word = "abc", dict = ["a", "c"].
    Expected result: False.
    """
    word = "abc"
    word_dict = {"a", "c"}
    assert word_break(word, word_dict) is False

def test_word_break_no_solution_different_dict():
    """
    Test a case where the word cannot be segmented even with a different dictionary.
    word = "abc", dict = ["b", "c"].
    Expected result: False.
    """
    word = "abc"
    word_dict = {"b", "c"}
    assert word_break(word, word_dict) is False

def test_word_break_empty_word():
    """
    Test the edge case where the input word is an empty string.
    The DP array size will be 1 (for index 0). dp_array[0] is True.
    The loop range(1, 1) is empty. It returns dp_array[-1] which is dp_array[0] = True.
    """
    word = ""
    word_dict = {"a", "b"}
    assert word_break(word, word_dict) is True

def test_word_break_word_in_dict():
    """
    Test the edge case where the entire word is present in the dictionary.
    word = "apple", dict = ["apple"].
    Expected result: True.
    """
    word = "apple"
    word_dict = {"apple"}
    assert word_break(word, word_dict) is True

def test_word_break_word_not_in_dict():
    """
    Test the edge case where no part of the word is in the dictionary.
    word = "apple", dict = {"app"}.
    Expected result: False.
    """
    word = "apple"
    word_dict = {"app"}
    assert word_break(word, word_dict) is False

def test_word_break_overlapping_prefix_match():
    """
    Test a case involving overlapping potential matches to ensure the DP logic handles it correctly.
    word = "aaaaa", dict = {"a", "aa", "aaa"}.
    Expected result: True (e.g., "aaa" + "aa").
    """
    word = "aaaaa"
    word_dict = {"a", "aa", "aaa"}
    assert word_break(word, word_dict) is True

def test_word_break_complex_case_multiple_paths():
    """
    Test a complex case requiring multiple successful segmentations to ensure DP state transitions are correct.
    word = "catsanddog", dict = ["cat", "cats", "and", "sand", "dog"].
    Expected result: True ("cats and dog" or "cat sand dog").
    """
    word = "catsanddog"
    word_dict = {"cat", "cats", "and", "sand", "dog"}
    assert word_break(word, word_dict) is True

def test_word_break_no_match_at_end():
    """
    Test a case where the prefix matches but the remaining suffix cannot be segmented.
    word = "abcd", dict = {"a", "bc"}.
    'a' matches, remaining "bcd". "b" matches, remaining "cd". "c" doesn't match.
    Expected result: False.
    """
    word = "abcd"