from dataclasses import dataclass
import pytest
from source_module import Token, LZ77Compressor

class TestToken:
    """Tests for the Token dataclass."""

    def test_token_repr(self):
        """Tests the __repr__ method of the Token class."""
        token = Token(1, 2, "c")
        assert repr(token) == '(1, 2, c)'
        assert str(token) == '(1, 2, c)'

class TestLZ77CompressorInit:
    """Tests for the LZ77Compressor initialization."""

    def test_initialization_default_window_size(self):
        """Tests initialization with default window size."""
        compressor = LZ77Compressor()
        assert compressor.window_size == 13
        assert compressor.lookahead_buffer_size == 6
        assert compressor.search_buffer_size == 7

    def test_initialization_custom_window_size(self):
        """Tests initialization with custom window size."""
        compressor = LZ77Compressor(window_size=20, lookahead_buffer_size=5)
        assert compressor.window_size == 20
        assert compressor.lookahead_buffer_size == 5
        assert compressor.search_buffer_size == 15

class TestLZ77CompressorCompress:
    """Tests for the compress method."""

    def test_compress_known_example_1(self):
        """Tests compression for 'ababcbababaa' based on doctest."""
        lz77_compressor = LZ77Compressor()
        expected = [(0, 0, 'a'), (0, 0, 'b'), (2, 2, 'c'), (4, 3, 'a'), (2, 2, 'a')]
        result = lz77_compressor.compress("ababcbababaa")
        assert result == expected

    def test_compress_known_example_2(self):
        """Tests compression for 'aacaacabcabaaac' based on doctest."""
        lz77_compressor = LZ77Compressor()
        expected = [(0, 0, 'a'), (1, 1, 'c'), (3, 4, 'b'), (3, 3, 'a'), (1, 2, 'c')]
        result = lz77_compressor.compress("aacaacabcabaaac")
        assert result == expected

    def test_compress_empty_string(self):
        """Tests compression of an empty string."""
        lz77_compressor = LZ77Compressor()
        result = lz77_compressor.compress("")
        assert result == []

    def test_compress_simple_no_match(self):
        """Tests compression where no matches are found (should result in many (0, 0, char) tokens)."""
        # Text: "abcde"
        # Expected behavior: Each character is encoded as (0, 0, next_char)
        lz77_compressor = LZ77Compressor()
        result = lz77_compressor.compress("abcde")
        # Based on _find_encoding_token logic when search_buffer is empty:
        # It should return Token(0, 0, char) for each character.
        assert len(result) == 5
        assert result[0].offset == 0 and result[0].length == 0 and result[0].indicator == 'a'
        assert result[1].offset == 0 and result[1].length == 0 and result[1].indicator == 'b'
        assert result[2].offset == 0 and result[2].length == 0 and result[2].indicator == 'c'
        assert result[3].offset == 0 and result[3].length == 0 and result[3].indicator == 'd'
        assert result[4].offset == 0 and result[4].length == 0 and result[4].indicator == 'e'

    def test_compress_boundary_condition_window_size(self):
        """Tests behavior when search buffer size limits the window."""
        # Set a very small window size to test buffer management
        compressor = LZ77Compressor(window_size=3, lookahead_buffer_size=1) # search_buffer_size = 2
        # Text: "aaaaa"
        # The search buffer will cycle/shrink.

# --- New tests from Iteration 2 ---
from dataclasses import dataclass
import pytest
from unittest.mock import patch
from source_module import Token, LZ77Compressor

def test_token_repr():
    """Test the __repr__ method of the Token dataclass."""
    token = Token(1, 2, "c")
    assert repr(token) == '(1, 2, c)'
    assert str(token) == '(1, 2, c)'

def test_lz77_compressor_initialization_default_window_size():
    """Test LZ77Compressor initialization with default window sizes."""
    lz77_compressor = LZ77Compressor()
    assert lz77_compressor.window_size == 13
    assert lz77_compressor.lookahead_buffer_size == 6
    assert lz77_compressor.search_buffer_size == 7

def test_lz77_compressor_initialization_custom_window_size():
    """Test LZ77Compressor initialization with custom window sizes."""
    lz77_compressor = LZ77Compressor(window_size=5, lookahead_buffer_size=2)
    assert lz77_compressor.window_size == 5
    assert lz77_compressor.lookahead_buffer_size == 2
    assert lz77_compressor.search_buffer_size == 3

def test_lz77_compressor_compress_known_example_1():
    """Test compress method with the first known example string."""
    lz77_compressor = LZ77Compressor()
    text = "ababcbababaa"
    expected = [(0, 0, 'a'), (0, 0, 'b'), (2, 2, 'c'), (4, 3, 'a'), (2, 2, 'a')]
    assert lz77_compressor.compress(text) == expected

def test_lz77_compressor_compress_known_example_2():
    """Test compress method with the second known example string."""
    lz77_compressor = LZ77Compressor()
    text = "aacaacabcabaaac"
    expected = [(0, 0, 'a'), (1, 1, 'c'), (3, 4, 'b'), (3, 3, 'a'), (1, 2, 'c')]
    assert lz77_compressor.compress(text) == expected

def test_lz77_compressor_compress_empty_string():
    """Test compress method with an empty input string."""
    lz77_compressor = LZ77Compressor()
    assert lz77_compressor.compress("") == []

def test_lz77_compressor_decompress_example_1():
    """Test decompress method with the first known example tokens."""
    lz77_compressor = LZ77Compressor()
    tokens = [Token(0, 0, 'c'), Token(0, 0, 'a'), Token(0, 0, 'b'), Token(0, 0, 'r'), Token(3, 1, 'c'), Token(2, 1, 'd'), Token(7, 4, 'r'), Token(3, 5, 'd')]
    expected = 'cabracadabrarrarrad'
    assert lz77_compressor.decompress(tokens) == expected

def test_lz77_compressor_decompress_example_2():
    """Test decompress method with the second known example tokens."""
    lz77_compressor = LZ77Compressor()
    tokens = [Token(0, 0, 'a'), Token(0, 0, 'b'), Token(2, 2, 'c'), Token(4, 3, 'a'), Token(2, 2, 'a')]
    expected = 'ababcbababaa'
    assert lz77_compressor.decompress(tokens) == expected

def test_lz77_compressor_decompress_example_3():
    """Test decompress method with the third known example tokens."""
    lz77_compressor = LZ77Compressor()