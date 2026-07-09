import collections
import pytest
from source_module import *

def test_word_squares_example_case():
    """
    Tests the word_squares function with the example provided in the docstring.
    Since the order of output doesn't matter, we check if the resulting list
    contains the expected squares.
    """
    words = ["area", "lead", "wall", "lady", "ball"]
    result = word_squares(words)
    
    # Expected squares based on the docstring example
    expected_square_1 = ["wall", "area", "lead", "lady"]
    expected_square_2 = ["ball", "area", "lead", "lady"]
    
    # Check if the result contains the two expected squares (order agnostic)
    assert len(result) == 2
    
    found_square_1 = all(word in result[0] for word in expected_square_1) or all(word in result[1] for word in expected_square_1)
    found_square_2 = all(word in result[0] for word in expected_square_2) or all(word in result[1] for word in expected_square_2)
    
    assert found_square_1 and found_square_2

def test_word_squares_simple_case_single_square():
    """
    Tests a simple case where only one word forms a square (or the logic handles it).
    If words are ["a", "a"], n=1. fulls[""] = ["a", "a"].
    build(["a"]) -> prefix="", next word is "a". build(["a", "a"]) -> squares.append(["a", "a"]).
    """
    words = ["a", "a"]
    result = word_squares(words)
    
    # Expected: One square ["a", "a"]
    assert len(result) == 1
    assert result[0] == ["a", "a"]

def test_word_squares_no_squares_possible():
    """
    Tests a case where no word square can be formed.
    Words must have the same length. If lengths are different, the initial setup
    might fail or produce unexpected results based on the code structure.
    The problem statement guarantees all words have the same length.
    We test a case where no common prefixes/suffixes lead to a full square.
    """
    # Words of length 2.
    # w1: ab, w2: cd.
    # build(["ab"]) -> prefix="", next word must start with 'b'. If no word starts with 'b', it stops.
    words = ["ab", "cd"]
    result = word_squares(words)
    
    # Since no word starts with 'b' (the last letter of "ab"), no square should be built.
    assert len(result) == 0

def test_word_squares_single_word_input():
    """
    Tests the case where the input list contains only one word.
    Since n = len(words[0]), and build starts with [word], it tries to find words
    that match the derived prefix/suffix. If only one word exists, it should fail
    to build a square of size 1 unless the logic handles len(square) == n correctly.
    
    If words = ["abc"], n=3. build(["abc"]).
    k=0: prefix="c". fulls["c"] = []. build stops.
    """
    words = ["abc"]
    result = word_squares(words)
    
    # Should result in an empty list as it cannot find a word to complete the square.
    assert len(result) == 0

def test_word_squares_all_same_word():
    """
    Tests the case where all input words are identical.
    If words = ["aaa", "aaa", "aaa"], n=3.
    build(["aaa"]) -> prefix="a". fulls["a"] = ["aaa", "aaa", "aaa"].
    It will recursively build ["aaa", "aaa", "aaa"].
    """
    words = ["aaa", "aaa", "aaa"]
    result = word_squares(words)
    
    # Expected: One square ["aaa", "aaa", "aaa"]
    assert len(result) == 1
    assert result[0] == ["aaa", "aaa", "aaa"]