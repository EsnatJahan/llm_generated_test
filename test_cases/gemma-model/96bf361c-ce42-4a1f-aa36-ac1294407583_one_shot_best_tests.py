import pytest
from source_module import RollingHash, rabin_karp

class TestRollingHash:
    """Tests for the RollingHash class."""

    def test_rolling_hash_initialization_basic(self):
        """Tests the __init__ method with a simple text and word size."""
        text = "abcde"
        size_word = 3
        rh = RollingHash(text, size_word)
        
        # Manual calculation check for 'abc' (a=1, b=2, c=3)
        # Hash = (1 * 26^2) + (2 * 26^1) + (3 * 26^0)
        # Hash = 676 + 52 + 3 = 731
        assert rh.hash == 731
        assert rh.window_start == 0
        assert rh.window_end == size_word

    def test_rolling_hash_initialization_full_window(self):
        """Tests initialization when text length equals word size."""
        text = "abc"
        size_word = 3
        rh = RollingHash(text, size_word)
        
        # Hash = (1 * 26^2) + (2 * 26^1) + (3 * 26^0) = 731
        assert rh.hash == 731
        assert rh.window_start == 0
        assert rh.window_end == 3

    def test_rolling_hash_initialization_larger_word_than_text(self):
        """Tests initialization when word size is larger than text length (should still initialize based on size_word)."""
        text = "abc"
        size_word = 5
        rh = RollingHash(text, size_word)
        
        # Only the first 3 characters contribute to the hash calculation based on the loop range(0, size_word)
        # i=0: (ord('a')-ord('a')+1) * 26^4 = 1 * 456976
        # i=1: (ord('b')-ord('a')+1) * 26^3 = 2 * 17576 = 35152
        # i=2: (ord('c')-ord('a')+1) * 26^2 = 3 * 676 = 2028
        expected_hash = 456976 + 35152 + 2028
        assert rh.hash == expected_hash
        assert rh.window_start == 0
        assert rh.window_end == 5

    def test_move_window_basic_step(self):
        """Tests the move_window method performs one correct step."""
        text = "abcde"
        size_word = 3
        rh = RollingHash(text, size_word)
        
        # Initial state: window_start=0, window_end=3, hash=731 (from 'abc')
        rh.move_window()
        
        # New window should be 'bcd' (start=1, end=4)
        assert rh.window_start == 1
        assert rh.window_end == 4
        
        # Manual check for 'bcd': (2 * 26^2) + (3 * 26^1) + (4 * 26^0)
        # Hash = 1352 + 78 + 4 = 1434
        assert rh.hash == 1434

    def test_move_window_boundary_condition_end_of_text(self):
        """Tests move_window when the window reaches the end of the text."""
        text = "abc"
        size_word = 3
        rh = RollingHash(text, size_word)
        
        # Initial state: window_start=0, window_end=3, hash=731
        # move_window should fail the condition: self.window_end <= len(self.text) - 1 (3 <= 3 - 1 is False)
        
        # We check if it attempts to move, but should not change state if the condition fails
        initial_hash = rh.hash
        initial_start = rh.window_start
        initial_end = rh.window_end
        
        rh.move_window