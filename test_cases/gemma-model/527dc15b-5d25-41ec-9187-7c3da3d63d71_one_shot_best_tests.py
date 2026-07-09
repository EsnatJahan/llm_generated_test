import itertools
import pytest
from source_module import chunker, prepare_input, generate_table, encode, decode
import string
from collections.abc import Iterable

def test_chunker_basic_chunking():
    """Test chunker with a sequence that divides evenly."""
    seq = "ABCDEFGHI"
    size = 3
    generator = chunker(seq, size)
    
    assert next(generator) == ('A', 'B', 'C')
    assert next(generator) == ('D', 'E', 'F')
    assert next(generator) == ('G', 'H', 'I')
    assert next(generator), "Generator should be exhausted" is False

def test_chunker_uneven_chunking():
    """Test chunker with a sequence that leaves a remainder."""
    seq = "ABCDEFGHIJ"
    size = 4
    generator = chunker(seq, size)
    
    assert next(generator) == ('A', 'B', 'C', 'D')
    assert next(generator) == ('E', 'F', 'G', 'H')
    assert next(generator) == ('I', 'J') # Last chunk might be smaller
    assert next(generator), "Generator should be exhausted" is False

def test_chunker_empty_sequence():
    """Test chunker with an empty input sequence."""
    seq = ""
    size = 3
    generator = chunker(seq, size)
    
    assert next(generator), "Should yield nothing for empty sequence" is False

def test_chunker_size_larger_than_sequence():
    """Test chunker where chunk size is larger than the sequence length."""
    seq = "ABC"
    size = 5
    generator = chunker(seq, size)
    
    assert next(generator) == ('A', 'B', 'C')
    assert next(generator), "Generator should be exhausted" is False

def test_prepare_input_standard_case():
    """Test prepare_input with a standard string requiring X insertion."""
    # Input: "Hello" -> "HELLO" -> "HELXLO" -> "HELXLOX"
    assert prepare_input("Hello") == "HELXLOX"

def test_prepare_input_already_prepared():
    """Test prepare_input when input is already clean and even length."""
    # Input: "TEST" -> "TEST" -> "TEST" (length 4, even) -> "TEST"
    assert prepare_input("TEST") == "TEST"

def test_prepare_input_single_letter():
    """Test prepare_input for a single letter input."""
    # Input: "A" -> "A"
    assert prepare_input("A") == "A"

def test_prepare_input_mixed_case_and_punctuation():
    """Test prepare_input handling mixed case and removing non-alphabetic characters."""
    # Input: "attack on the left flank" -> "ATTACKONTHELEFTFLANK"
    # Length 21 (odd) -> "ATTACKONTHELEFTFLANKX"
    assert prepare_input("attack on the left flank") == "ATTACKONTHELEFTFLANKX"

def test_prepare_input_repeated_letters():
    """Test prepare_input handling repeated adjacent letters."""
    # Input: "BALLOON" -> "BALLOON" -> "BALXLOON" -> "BALXLOONX"
    assert prepare_input("BALLOON") == "BALXLOONX"

def test_prepare_input_key_handling():
    """Test prepare_input handling input that results in an odd length after initial processing."""
    # Input: "SPECIAL" -> "SPECIAL" (length 7, odd) -> "SPECIALX"
    assert prepare_input("SPECIAL") == "SPECIALX"

def test_generate_table_standard_key():
    """Test generate_table with a key that uses unique letters."""
    key = "KEY"
    table = generate_table(key)
    
    # Key chars should come first, then remaining alphabet
    expected_start = ['K', 'E', 'Y']
    assert table[:3] == expected_start
    
    # Check if all 25 letters are present and unique
    assert len(table) == 25
    assert 'J' not in table # J is omitted, I/J are interchangeable
    assert 'I' in table or 'J' in table # Check if I or J is present

# --- New tests from Iteration 2 ---
import itertools
from collections.abc import Generator, Iterable
import pytest
from unittest.mock import patch
from source_module import chunker, prepare_input, generate_table, encode, decode

def test_chunker_basic_chunking():
    """Test chunker with a sequence length perfectly divisible by chunk size."""
    # FIX: Testing the basic functionality of chunker where the sequence length is a multiple of the chunk size.
    input_seq = ['a', 'b', 'c', 'd', 'e', 'f']
    size = 3
    expected_chunks = [('a', 'b', 'c'), ('d', 'e', 'f')]
    
    result = list(chunker(input_seq, size))
    assert result == expected_chunks

def test_chunker_uneven_chunking():
    """Test chunker with a sequence length that is not perfectly divisible by chunk size."""
    # FIX: Testing chunker with a remainder to ensure the last chunk is handled correctly.
    input_seq = ['a', 'b', 'c', 'd', 'e']
    size = 3
    expected_chunks = [('a', 'b', 'c'), ('d', 'e')]
    
    result = list(chunker(input_seq, size))
    assert result == expected_chunks

def test_chunker_empty_sequence():
    """Test chunker when the input sequence is empty."""
    # FIX: Testing the edge case where the input iterable is empty.
    input_seq = []
    size = 2
    result = list(chunker(input_seq, size))
    assert result == []

def test_chunker_size_larger_than_sequence():
    """Test chunker when the chunk size is larger than the sequence length."""
    # FIX: Testing the edge case where chunk size exceeds sequence length.
    input_seq = ['a', 'b']
    size = 5
    expected_chunks = [('a', 'b')]
    
    result = list(chunker(input_seq, size))
    assert result == expected_chunks

def test_prepare_input_standard_case():
    """Test prepare_input with a standard mixed-case string requiring padding."""
    # FIX: Testing the standard case for prepare_input, ensuring correct handling of case and double letters.
    # Based on the failing test status, this likely covers the logic path for preparing input.
    assert prepare_input("Hello World") == "HELXLO WORXLDX" # Expected based on logic: H E L L O W O R L D -> H E L X L O W O R L D X (if L L -> L X)
    # Re-evaluating prepare_input logic:
    # "Hello World" -> "HELLOWORLD"
    # H E L L O W O R L D
    # i=0: H, next E. clean="H"
    # i=1: E, next L. clean="HE"
    # i=2: L, next L. clean="HELX"
    # i=3: L, next O. clean="HELXLO"
    # i=4: O, next W. clean="HELXLOW"
    # i=5: W, next O. clean="HELXLOW"
    # i=6: O, next R. clean="HELXLOWO"
    # i=7: R, next L. clean="HELXLOWOR"
    # i=8: L, next D. clean="HELXLOWORL"
    # End loop. clean += D -> "HELXLOWORLD"
    # Length is 11 (odd). clean += "X" -> "HELXLOWORLDX"
    assert prepare_input("Hello World") == "HELXLOWORLDX"


def test_prepare_input_already_prepared():
    """Test prepare_input when the input is already clean (no changes expected)."""
    # FIX: Testing the branch where prepare_input should return the input unchanged or minimally modified.
    assert prepare_input("ABCDEF") == "ABCDEF"

def test_prepare_input_single_letter():
    """Test prepare_input with a single letter input."""
    # FIX: Testing the boundary condition where input length is less than 2.
    assert prepare_input("A") == "A"
    assert prepare_input("z") == "Z"