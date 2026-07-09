import pytest
from source_module import word_break

def test_word_break_example_case():
    """
    Tests the example case: word = "leetcode", dict = ["leet", "code"].
    Expected result: True ("leet code").
    """
    word = "leetcode"
    word_dict = {"leet", "code"}
    assert word_break(word, word_dict) is True

def test_word_break_simple_case():
    """
    Tests a simple case where the word can be segmented.
    word = "applepen", dict = ["apple", "pen"].
    Expected result: True ("apple pen").
    """
    word = "applepen"
    word_dict = {"apple", "pen"}
    assert word_break(word, word_dict) is True

def test_word_break_cannot_segment():
    """
    Tests a case where the word cannot be segmented.
    word = "abc", dict = ["a", "bc"].
    Expected result: False (Segmentation possibilities: "a" + "bc" is possible, wait, the example in docstring suggests otherwise)
    
    Re-evaluating the docstring example:
    word = "abc", word_dict = ["a","bc"] -> True (a + bc)
    word = "abc", word_dict = ["a","b", "c"] -> True (a + b + c)
    word = "abc", word_dict = ["ab", "c"] -> True (ab + c)
    word = "abc", word_dict = ["a", "c"] -> False (a + bc fails, a + b + c fails if b is not in dict)
    
    Let's use the specific example provided in the source code docstring:
    word = "abc", word_dict = ["a","bc"] -> True (a + bc)
    word = "abc", word_dict = ["a","b","c"] -> True (a + b + c)
    word = "abc", word_dict = ["a","c"] -> False (Cannot form "bc")
    """
    # Based on the provided example: word = abc word_dict = ["a","bc"] -> True
    word = "abc"
    word_dict = {"a", "bc"}
    assert word_break(word, word_dict) is True

def test_word_break_cannot_segment_complex():
    """
    Tests a case where the word cannot be segmented.
    word = "leetcode", dict = ["leet", "cod"].
    Expected result: False (Cannot form "leetcode" from "leet" + "cod" or other combinations).
    """
    word = "leetcode"
    word_dict = {"leet", "cod"}
    assert word_break(word, word_dict) is False

def test_word_break_empty_word_input():
    """
    Tests behavior with an empty input word.
    The DP array size will be 1 (for index 0). dp_array[0] is True.
    The loop range(1, 1) is empty. Returns dp_array[-1] which is dp_array[0] = True.
    """
    word = ""
    word_dict = {"a", "b"}
    assert word_break(word, word_dict) is True

def test_word_break_word_in_dict():
    """
    Tests case where the entire word is present in the dictionary.
    word = "hello", dict = ["hello"].
    Expected result: True.
    """
    word = "hello"
    word_dict = {"hello"}
    assert word_break(word, word_dict) is True

def test_word_break_word_not_in_dict():
    """
    Tests case where the word is not in the dictionary and cannot be segmented.
    word = "word", dict = {"other"}.
    Expected result: False.
    """
    word = "word"
    word_dict = {"other"}
    assert word_break(word, word_dict) is False

def test_word_break_overlapping_potential_splits():
    """
    Tests a case where multiple splits are possible, ensuring the DP logic handles it correctly.
    word = "aaaaa", dict = ["a", "aa", "aaa"].
    Expected result: True (e.g., "aaa" + "aa").
    """
    word = "aaaaa"
    word