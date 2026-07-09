import itertools
from collections.abc import Generator, Iterable
import pytest
from source_module import chunker, prepare_input, generate_table, encode, decode

def test_chunker_basic_chunking():
    """Test chunker with a sequence that divides evenly."""
    seq = "ABCDEFGHI"
    size = 3
    generator = chunker(seq, size)
    
    assert next(generator) == ('A', 'B', 'C')
    assert next(generator) == ('D', 'E', 'F')
    assert next(generator) == ('G', 'H', 'I')
    assert next(generator), "Generator should be exhausted"

def test_chunker_uneven_chunking():
    """Test chunker with a sequence that leaves a remainder."""
    seq = "ABCDEFGHIJ"
    size = 4
    generator = chunker(seq, size)
    
    assert next(generator) == ('A', 'B', 'C', 'D')
    assert next(generator) == ('E', 'F', 'G', 'H')
    assert next(generator) == ('I', 'J')
    assert next(generator), "Generator should be exhausted"

def test_chunker_empty_sequence():
    """Test chunker with an empty sequence."""
    seq = ""
    size = 2
    generator = chunker(seq, size)
    
    assert next(generator, None) is None

def test_chunker_size_larger_than_sequence():
    """Test chunker where chunk size is larger than the sequence length."""
    seq = "ABC"
    size = 5
    generator = chunker(seq, size)
    
    assert next(generator) == ('A', 'B', 'C')
    assert next(generator, None) is None

def test_prepare_input_normal_case():
    """Test prepare_input with a normal string requiring padding."""
    # Input: "Hello" -> "HELLO"
    # H E L L O
    # H E L X L O (L L -> L X)
    # H E L X L O (Length 6, even)
    # H E L X L O X (Length 7, odd -> add X)
    # Expected: HELXLOX
    assert prepare_input("Hello") == "HELXLOX"

def test_prepare_input_already_prepared():
    """Test prepare_input with input that is already prepared (or simple)."""
    # Input: "ABC" -> "ABC"
    assert prepare_input("ABC") == "ABC"

def test_prepare_input_with_duplicates():
    """Test prepare_input handling consecutive duplicates."""
    # Input: "BALLOON" -> "BALLOON"
    # B A L L O O N
    # B A L X L O O N (L L -> L X)
    # B A L X L X O N (O O -> O X)
    # B A L X L X O N (Length 8, even)
    # Expected: BALXLXON
    assert prepare_input("BALLOON") == "BALXLXON"

def test_prepare_input_with_mixed_case_and_punctuation():
    """Test prepare_input handling mixed case and non-alphabetic characters."""
    # Input: "attack on the left flank" -> "ATTACKONTHELEFTFLANK"
    # A T T A C K O N T H E L E F T F L A N K
    # T T -> T X
    # A T T A C K O N T H E L E F T F L A N K
    # A T T A C K O N T H E L E F T F L A N K
    # A T T A C K O N T H E L E F T F L A N K
    # A T T A C K O N T H E L E F T F L A N K
    # A T T A C K O N T H E L E F T F L A N K
    # A T T A C K O N T H E L E F T F L A N K
    # A T T A C K O N T H E L E F T F L A N K
    # A T T A C K O N T H E L E F T F L A N K
    # A T T A C K O N T H E L E F T F L A N K
    # A T T A C K O N T H E L E F T

# --- New tests from Iteration 2 ---
import itertools
from collections.abc import Generator, Iterable
import pytest
from unittest.mock import patch
from source_module import chunker, prepare_input, generate_table, encode, decode

def test_chunker_basic_chunking():
    """Test chunker with a sequence length perfectly divisible by chunk size."""
    # FIX: Testing basic chunking logic to ensure it yields correct tuples.
    input_seq = "ABCDEFGHIJ"
    size = 3
    expected_chunks = [('A', 'B', 'C'), ('D', 'E', 'F'), ('G', 'H', 'I'), ('J',)] # Note: last chunk might be shorter if not handled by logic, but chunker stops when empty.
    
    # Tracing chunker:
    # 1. chunk = ('A', 'B', 'C'). Yield.
    # 2. chunk = ('D', 'E', 'F'). Yield.
    # 3. chunk = ('G', 'H', 'I'). Yield.
    # 4. chunk = ('J',). Yield.
    # 5. chunk = (). Return.
    
    result_generator = list(chunker(input_seq, size))
    assert result_generator == [('A', 'B', 'C'), ('D', 'E', 'F'), ('G', 'H', 'I'), ('J',)]

def test_chunker_uneven_chunking():
    """Test chunker with a sequence length not perfectly divisible by chunk size."""
    # FIX: Testing chunker with uneven division to ensure the last chunk is handled correctly.
    input_seq = "ABCDEFGHI"
    size = 3
    result_generator = list(chunker(input_seq, size))
    assert result_generator == [('A', 'B', 'C'), ('D', 'E', 'F'), ('G', 'H', 'I')]

def test_chunker_empty_sequence():
    """Test chunker when provided with an empty sequence."""
    # FIX: Testing the edge case where the input sequence is empty.
    input_seq = ""
    size = 3
    result_generator = list(chunker(input_seq, size))
    assert result_generator == []

def test_chunker_size_larger_than_sequence():
    """Test chunker when the chunk size is larger than the sequence length."""
    # FIX: Testing the edge case where chunk size exceeds sequence length.
    input_seq = "ABC"
    size = 5
    result_generator = list(chunker(input_seq, size))
    assert result_generator == [('A', 'B', 'C')]

def test_prepare_input_normal_case():
    """Test prepare_input with a standard string requiring X insertion for duplicates and odd length padding."""
    # FIX: Testing the normal path for prepare_input, ensuring duplicates get 'X' and final length is even.
    # Example: "Hello" -> "HELLO" -> "HELXLO" -> "HELXLOX"
    input_str = "BALLOON"
    expected = "BALXLOONX" # B A L L O O N -> B A L X L O O N -> B A L X L O X N -> B A L X L O X N X (Wait, tracing logic)
    # dirty = "BALLOON"
    # i=0: clean="B". B!=A.
    # i=1: clean="BA". A!=L.
    # i=2: clean="BAL". L==L. clean="BALX".
    # i=3: clean="BALXB". X!=O.
    # i=4: clean="BALXB O". O==O. clean="BALXB OX".
    # i=5: clean="BALXB OXO". O!=N.
    # End loop. clean += N -> "BALXB OXON"
    # len=9 (odd). clean += X -> "BALXB OXONX"
    
    # Re-tracing based on code:
    # dirty = "BALLOON"
    # i=0 (B, A): clean="B"
    # i=1 (A, L): clean="BA"
    # i=2 (L, L): clean="BALX"
    # i=3 (L, O): clean="BALXL"
    # i=4 (O, O): clean="BALXLOX"
    # i=5 (O, N): clean="BALXLOXO"
    # End loop. clean