import collections
import pytest
from source_module import *

def test_word_squares_example_case():
    """Tests the word_squares function with the example provided in the docstring."""
    words = ["area", "lead", "wall", "lady", "ball"]
    result = word_squares(words)
    
    # The expected output structure is a list of word squares, where each word square
    # is a list of words (rows). The order of squares and the order within squares
    # might vary, so we check the content.
    
    expected_square_1 = ["wall", "area", "lead", "lady"]
    expected_square_2 = ["ball", "area", "lead", "lady"]
    
    assert len(result) == 2
    
    found_square_1 = False
    found_square_2 = False
    
    for square in result:
        if sorted(square) == sorted(expected_square_1):
            found_square_1 = True
        if sorted(square) == sorted(expected_square_2):
            found_square_2 = True
            
    assert found_square_1
    assert found_square_2

def test_word_squares_simple_case_single_square():
    """Tests a simple case where only one word is provided, resulting in one square."""
    words = ["abc"]
    result = word_squares(words)
    
    # If n=3, the only possible square is [[word1], [word2], [word3]] where word_k[0] == word_k[2]
    # Since we only have one word, the logic seems to build based on prefixes.
    # n = len(words[0]) = 3.
    # fulls: {"": ["abc"], "a": ["abc"], "ab": ["abc"]}
    # build(["abc"]) -> prefix="c". fulls["c"] is empty. This path seems flawed based on the implementation logic.
    
    # Let's trace the implementation for words=["abc"], n=3:
    # fulls = {"": ["abc"], "a": ["abc"], "ab": ["abc"]}
    # build(["abc"]): len=1 != 3. prefix = "c" (word[0][len(square)] -> "a"[3] -> Index Error if word length is 3)
    # Wait, the code uses square[k][len(square)]. If square=["abc"], len(square)=1.
    # k=0: prefix += square[0][1] = "b"
    # k=1: prefix += square[1][1] -> IndexError if len(square) > 1.
    
    # Re-reading the implementation:
    # prefix = ""
    # for k in range(len(square)):
    #     prefix += square[k][len(square)]
    
    # If square = ["abc"], len(square) = 1.
    # k=0: prefix += square[0][1] = "b"
    # Loop finishes. prefix = "b".
    # fulls["b"] is empty. build stops.
    # This implies that for a single word, it will likely return [].
    
    assert result == []

def test_word_squares_edge_case_empty_input():
    """Tests the behavior when an empty list of words is provided."""
    words = []
    result = word_squares(words)
    assert result == []

def test_word_squares_edge_case_words_of_length_one():
    """Tests the case where all words have length 1."""
    # n=1. words=["a", "b"].
    # fulls: {"": ["a", "b"]}
    # build(["a"]): len=1. prefix = "a"[1] -> IndexError if word length is 1.
    # If word="a", len(word)=1. square[0][1] -> IndexError.
    
    # Assuming the constraint "Word length is at least 1" means we must handle length 1.
    # If word="a", len(word)=1. square[0][1] will fail.
    
    # Based on the constraints (Word length is at least 1 and at most 5), 
    # if length is 1, accessing index 1 fails. We test based on expected failure or safe behavior.
    
    # Since the implementation relies on word[len(square