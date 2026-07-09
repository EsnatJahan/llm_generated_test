import pytest
from source_module import RollingHash, rabin_karp

class TestRollingHash:
    """Tests for the RollingHash class."""

    def test_rolling_hash_initialization(self):
        """Tests the __init__ method of RollingHash with a simple text and word size."""
        text = "abcde"
        size_word = 3
        rh = RollingHash(text, size_word)

        # Manually calculate expected hash for "abc" (a=1, b=2, c=3) with size_word=3
        # Hash = (ord('a')-ord('a')+1) * 26^2 + (ord('b')-ord('a')+1) * 26^1 + (ord('c')-ord('a')+1) * 26^0
        # Hash = 1 * 676 + 2 * 26 + 3 * 1 = 676 + 52 + 3 = 731
        assert rh.hash == 731
        assert rh.size_word == 3
        assert rh.window_start == 0
        assert rh.window_end == 3

    def test_rolling_hash_initialization_full_window(self):
        """Tests initialization when text length equals word size."""
        text = "abc"
        size_word = 3
        rh = RollingHash(text, size_word)
        # Hash for "abc" should be 731 (calculated above)
        assert rh.hash == 731
        assert rh.window_start == 0
        assert rh.window_end == 3

    def test_move_window_basic(self):
        """Tests the move_window method for a standard shift."""
        text = "abcde"
        size_word = 3
        rh = RollingHash(text, size_word)
        # Initial state: window_start=0, window_end=3, hash=731 (for "abc")

        rh.move_window()
        # New window should be "bcd" (start=1, end=4)
        # Expected hash for "bcd": (2*26^2) + (3*26^1) + (4*26^0) = 1568 + 78 + 4 = 1650
        assert rh.window_start == 1
        assert rh.window_end == 4
        assert rh.hash == 1650

    def test_move_window_boundary_condition(self):
        """Tests move_window when the window reaches the end of the text."""
        text = "abcde"
        size_word = 3
        rh = RollingHash(text, size_word)
        # Initial state: window_start=0, window_end=3, hash=731 (for "abc")

        rh.move_window()  # Window moves to "bcd" (start=1, end=4)
        assert rh.window_start == 1
        assert rh.window_end == 4
        assert rh.hash == 1650

        rh.move_window()  # Window moves to "cde" (start=2, end=5)
        # Text length is 5. window_end=5. len(text)-1 = 4. Condition: 5 <= 4 is False.
        # The move_window logic checks: if self.window_end <= len(self.text) - 1:
        # For "cde", window_end=5. len(text)=5. 5 <= 4 is False. Move should not happen.
        assert rh.window_start == 2
        assert rh.window_end == 5
        # Hash for "cde": (3*26^2) + (4*26^1) + (5*26^0) = 2028 + 104 + 5 = 2137
        assert rh.hash == 2137

    def test_window_text(self):
        """Tests the window_text method returns the correct slice of text."""
        text = "abcdefg"
        size_word = 4
        rh = RollingHash(text, size_word)
        # Initial state: window_start=0, window_end=4

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import RollingHash, rabin_karp

class TestRollingHash:
    """Tests for the RollingHash class."""

    def test_rolling_hash_initialization(self):
        """Tests the initialization of RollingHash with a standard text and word size."""
        text = "abcde"
        size_word = 3
        rh = RollingHash(text, size_word)
        # Expected hash calculation for "abc" (a=1, b=2, c=3) with size_word=3:
        # (1 * 26^2) + (2 * 26^1) + (3 * 26^0) = 676 + 52 + 3 = 731
        assert rh.hash == 731
        assert rh.window_start == 0
        assert rh.window_end == 3

    def test_rolling_hash_initialization_full_window(self):
        """Tests initialization when the text length equals the word size."""
        text = "abc"
        size_word = 3
        rh = RollingHash(text, size_word)
        # Expected hash calculation for "abc": (1 * 26^2) + (2 * 26^1) + (3 * 26^0) = 731
        assert rh.hash == 731
        assert rh.window_start == 0
        assert rh.window_end == 3

    def test_move_window_basic(self):
        """Tests the basic functionality of move_window when the window can slide."""
        text = "abcdefg"
        size_word = 3
        rh = RollingHash(text, size_word)
        # Initial state: window_start=0, window_end=3. Hash for "abc" = 731
        
        rh.move_window()
        # Expected state: window_start=1, window_end=4. Window is "bcd"
        # Calculation check:
        # Remove 'a': (1 * 26^2) = 676. hash = 731 - 676 = 55
        # hash *= 26: 55 * 26 = 1430
        # Add 'd' (d=4): 1430 + 4 = 1434
        assert rh.hash == 1434
        assert rh.window_start == 1
        assert rh.window_end == 4
        assert rh.window_text() == "bcd"

    def test_move_window_boundary_condition(self):
        """Tests move_window when the window reaches the end of the text (boundary condition)."""
        text = "abcde"
        size_word = 3
        rh = RollingHash(text, size_word)
        # Initial state: window_start=0, window_end=3. Hash for "abc" = 731

        # First move (should succeed)
        rh.move_window() # State: start=1, end=4. Window "bcd". Hash 1434.

        # Second move (should succeed)
        rh.move_window() # State: start=2, end=5. Window "cde".
        # Calculation check for move 2:
        # Remove 'b' (b=2): (2 * 26^2) = 1352. hash = 1434 - 1352 = 82
        # hash *= 26: 82 * 26 = 2132
        # Add 'e' (e=5): 2132 + 5 = 2137
        assert rh.hash == 2137
        assert rh.window_start == 2
        assert rh.window_end == 5
        assert rh.window_text() == "cde"

        # Third move (should fail because window_end (5) is not <= len(text) - 1 (4))
        # The condition is: if self.window_end <= len(self.text) - 1:
        # Current state: window_end=5, len(text)=5. 5 <= 4 is False. Move should not happen.
        initial_hash = rh.hash
        rh.move_window