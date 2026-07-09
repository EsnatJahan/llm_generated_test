import pytest
from source_module import create_ngram

def test_create_ngram_example_one():
    """Test create_ngram with the first doctest example."""
    sentence = "I am a sentence"
    ngram_size = 2
    expected = ['I ', ' a', 'am', 'm ', ' a', 'a ', ' s', 'se', 'en', 'nt', 'te', 'en', 'nc', 'ce']
    assert create_ngram(sentence, ngram_size) == expected

def test_create_ngram_example_two():
    """Test create_ngram with the second doctest example."""
    sentence = "I am an NLPer"
    ngram_size = 2
    expected = ['I ', ' a', 'am', 'm ', ' a', 'an', 'n ', ' N', 'NL', 'LP', 'Pe', 'er']
    assert create_ngram(sentence, ngram_size) == expected

def test_create_ngram_large_ngram_returns_empty():
    """Test create_ngram where ngram_size is larger than the sentence length."""
    sentence = "This is short"
    ngram_size = 50
    expected = []
    assert create_ngram(sentence, ngram_size) == expected

def test_create_ngram_ngram_size_one():
    """Test create_ngram with ngram_size of 1."""
    sentence = "abc"
    ngram_size = 1
    # Expected: ['a', 'b', 'c']
    expected = ['a', 'b', 'c']
    assert create_ngram(sentence, ngram_size) == expected

def test_create_ngram_ngram_size_equals_sentence_length():
    """Test create_ngram where ngram_size equals the sentence length."""
    sentence = "test"
    ngram_size = 4
    # Expected: ['test']
    expected = ['test']
    assert create_ngram(sentence, ngram_size) == expected

def test_create_ngram_empty_string():
    """Test create_ngram with an empty input string."""
    sentence = ""
    ngram_size = 2
    # len("") - 2 + 1 = -1. range(-1) is empty.
    expected = []
    assert create_ngram(sentence, ngram_size) == expected

def test_create_ngram_ngram_size_zero_edge_case():
    """Test create_ngram with ngram_size of 0 (should behave like ngram_size=1 or handle range correctly)."""
    sentence = "abc"
    ngram_size = 0
    # range(len(sentence) - 0 + 1) = range(4) -> i = 0, 1, 2, 3
    # sentence[i : i + 0] is always ""
    expected = ['', '', '', '']
    assert create_ngram(sentence, ngram_size) == expected