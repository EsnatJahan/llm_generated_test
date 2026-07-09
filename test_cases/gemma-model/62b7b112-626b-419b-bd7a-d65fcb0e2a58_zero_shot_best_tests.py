import pytest
from source_module import create_ngram

def test_create_ngram_standard_case_1():
    """Test create_ngram with a standard sentence and ngram size of 2."""
    sentence = "I am a sentence"
    ngram_size = 2
    expected = ['I ', ' a', 'am', 'm ', ' a', 'a ', ' s', 'se', 'en', 'nt', 'te', 'en', 'nc', 'ce']
    assert create_ngram(sentence, ngram_size) == expected

def test_create_ngram_standard_case_2():
    """Test create_ngram with a different sentence and ngram size of 2."""
    sentence = "I am an NLPer"
    ngram_size = 2
    expected = ['I ', ' a', 'am', 'm ', ' a', 'an', 'n ', ' N', 'NL', 'LP', 'Pe', 'er']
    assert create_ngram(sentence, ngram_size) == expected

def test_create_ngram_large_ngram_exceeds_length():
    """Test create_ngram where ngram_size is larger than the sentence length, expecting an empty list."""
    sentence = "This is short"
    ngram_size = 50
    expected = []
    assert create_ngram(sentence, ngram_size) == expected

def test_create_ngram_ngram_size_one():
    """Test create_ngram with ngram_size of 1, expecting individual characters."""
    sentence = "abc"
    ngram_size = 1
    expected = ['a', 'b', 'c']
    assert create_ngram(sentence, ngram_size) == expected

def test_create_ngram_ngram_size_equals_length():
    """Test create_ngram where ngram_size equals the sentence length, expecting one ngram."""
    sentence = "short"
    ngram_size = 5
    expected = ['short']
    assert create_ngram(sentence, ngram_size) == expected

def test_create_ngram_empty_string():
    """Test create_ngram with an empty input string."""
    sentence = ""
    ngram_size = 2
    # len("") - 2 + 1 = -1 + 1 = 0. range(0) is empty.
    expected = []
    assert create_ngram(sentence, ngram_size) == expected

def test_create_ngram_ngram_size_zero_edge_case():
    """Test create_ngram with ngram_size of 0. This should result in an error or specific behavior based on range."""
    # range(len(sentence) - 0 + 1) -> range(len(sentence) + 1)
    # Slicing sentence[i : i + 0] results in an empty string ""
    sentence = "test"
    ngram_size = 0
    # For i=0: sentence[0:0] = ""
    # For i=1: sentence[1:1] = ""
    # ...
    # For i=4: sentence[4:4] = ""
    # For i=5: sentence[5:5] -> Index out of bounds if we strictly follow the loop range, but range is len(sentence) + 1
    # len("test") = 4. range(5) -> i=0, 1, 2, 3, 4
    # i=0: "test"[0:0] = ""
    # i=1: "test"[1:1] = ""
    # i=2: "test"[2:2] = ""
    # i=3: "test"[3:3] = ""
    # i=4: "test"[4:4] = "" (since len=4, index 4 is out of bounds for start, but slicing handles it)
    expected = ["", "", "", "", ""]
    assert create_ngram(sentence, ngram_size) == expected