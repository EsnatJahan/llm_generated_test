import pytest
from source_module import BoyerMooreSearch

def test_init_initializes_attributes_correctly():
    """Test that the __init__ method correctly sets text, pattern, and lengths."""
    text = "ABCDE"
    pattern = "CDE"
    bms = BoyerMooreSearch(text=text, pattern=pattern)
    assert bms.text == text
    assert bms.pattern == pattern
    assert bms.textLen == 5
    assert bms.patLen == 3

def test_match_in_pattern_char_found_at_end():
    """Test match_in_pattern when the character is found at the last position of the pattern."""
    bms = BoyerMooreSearch(text="...", pattern="AB")
    # Pattern is "AB". 'B' is at index 1.
    assert bms.match_in_pattern("B") == 1

def test_match_in_pattern_char_found_at_start():
    """Test match_in_pattern when the character is found at the first position of the pattern."""
    bms = BoyerMooreSearch(text="...", pattern="AB")
    # Pattern is "AB". 'A' is at index 0.
    assert bms.match_in_pattern("A") == 0

def test_match_in_pattern_char_not_found():
    """Test match_in_pattern when the character is not present in the pattern."""
    bms = BoyerMooreSearch(text="...", pattern="AB")
    assert bms.match_in_pattern("Z") == -1

def test_match_in_pattern_pattern_length_one():
    """Test match_in_pattern with a pattern of length 1."""
    bms = BoyerMooreSearch(text="ABC", pattern="A")
    assert bms.match_in_pattern("A") == 0
    assert bms.match_in_pattern("B") == -1

def test_mismatch_in_text_mismatch_found():
    """Test mismatch_in_text when a mismatch occurs and returns the correct index."""
    # Text="ABAABA", Pattern="AB" (Length 2)
    # current_pos=2: Text[2:4] is "AA". Pattern is "AB".
    # Comparison: Text[2+1] ('A') vs Pattern[1] ('B'). Mismatch.
    # Mismatch index should be current_pos + 1 = 3.
    bms = BoyerMooreSearch(text="ABAABA", pattern="AB")
    assert bms.mismatch_in_text(2) == 3

def test_mismatch_in_text_full_match():
    """Test mismatch_in_text when the entire pattern matches the text block."""
    # Text="ABAB", Pattern="AB"
    # current_pos=0: Text[0:2] is "AB". Match. Should return -1.
    bms = BoyerMooreSearch(text="ABAB", pattern="AB")
    assert bms.mismatch_in_text(0) == -1

def test_mismatch_in_text_mismatch_at_start():
    """Test mismatch_in_text when mismatch occurs at the very beginning of the text block."""
    # Text="XAB", Pattern="AB"
    # current_pos=0: Text[0] ('X') vs Pattern[0] ('A'). Mismatch. Returns 0.
    bms = BoyerMooreSearch(text="XAB", pattern="AB")
    assert bms.mismatch_in_text(0) == 0

def test_mismatch_in_text_mismatch_at_end():
    """Test mismatch_in_text when mismatch occurs at the very end of the text block."""
    # Text="ABX", Pattern="AB"
    # current_pos=1: Text[1:3] is "BX".
    # Comparison: Text[1+1] ('X') vs Pattern[1] ('B'). Mismatch. Returns 1 + 1 = 2.
    bms = BoyerMooreSearch(text="ABX", pattern="AB")
    assert bms.mismatch_in_text(1) == 2

def test_bad_character_heuristic_known_case():
    """Test bad_character_heuristic using the documented example."""
    # Text="ABAABA", Pattern="AB"
    # Expected: [0, 3]

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import BoyerMooreSearch

def test_match_in_pattern_char_found_at_end():
    """Test match_in_pattern when the character is found at the last position of the pattern."""
    bms = BoyerMooreSearch(text="ABAABA", pattern="AB")
    # Pattern is "AB". 'B' is at index 1.
    assert bms.match_in_pattern("B") == 1

def test_match_in_pattern_char_found_at_start():
    """Test match_in_pattern when the character is found at the first position of the pattern."""
    bms = BoyerMooreSearch(text="ABAABA", pattern="AB")
    # Pattern is "AB". 'A' is at index 0.
    assert bms.match_in_pattern("A") == 0

def test_match_in_pattern_char_not_found():
    """Test match_in_pattern when the character is not present in the pattern."""
    bms = BoyerMooreSearch(text="ABAABA", pattern="AB")
    assert bms.match_in_pattern("C") == -1

def test_match_in_pattern_pattern_length_one():
    """Test match_in_pattern when the pattern has length 1."""
    bms = BoyerMooreSearch(text="AAAAA", pattern="A")
    assert bms.match_in_pattern("A") == 0
    assert bms.match_in_pattern("B") == -1

def test_mismatch_in_text_mismatch_found():
    """Test mismatch_in_text when a mismatch occurs within the pattern comparison."""
    bms = BoyerMooreSearch(text="ABAABA", pattern="AB")
    # text="ABAABA", pattern="AB"
    # i=0: T[0]='A', P[1]='B'. Mismatch. Returns current_pos + i = 0 + 1 = 1. Wait, doctest expects 3.
    # Let's trace doctest: bms.mismatch_in_text(2) -> 3
    # current_pos = 2. Text block starts at index 2: "AABA"
    # i=1: P[1]='B', T[2+1]=T[3]='A'. Mismatch. Returns current_pos + i = 2 + 1 = 3. Correct.
    assert bms.mismatch_in_text(2) == 3

def test_mismatch_in_text_full_match():
    """Test mismatch_in_text when the pattern matches the text block entirely (should return -1)."""
    bms = BoyerMooreSearch(text="ABAABA", pattern="AB")
    # Test position 0: Text block "AB" matches pattern "AB". Should return -1.
    assert bms.mismatch_in_text(0) == -1

def test_bad_character_heuristic_standard_case():
    """Test bad_character_heuristic with the standard example from the docstring."""
    bms = BoyerMooreSearch(text="ABAABA", pattern="AB")
    # Expected: [0, 3]
    assert bms.bad_character_heuristic() == [0, 3]

def test_bad_character_heuristic_no_match_positions():
    """Test bad_character_heuristic when no full matches are found (all mismatches)."""
    # Text="ABCDE", Pattern="XY"
    bms = BoyerMooreSearch(text="ABCDE", pattern="XY")
    # i=0: T[0]='A', P[1]='Y'. Mismatch. match_in_pattern('A') -> -1. i = 0 - (-1) = 1.
    # i=1: T[1]='B', P[1]='Y'. Mismatch. match_in_pattern('B') -> -1. i = 1 - (-1) = 2.
    # i=2: T[2]='C', P[1]='Y'. Mismatch. match_in_pattern('C') -> -1. i = 2 - (-1) = 3.
    # i=3: T[3]='D', P[1]='Y'. Mismatch. match_in_pattern('D') -> -1. i = 3 - (-1) = 4.
    # Positions should be [0, 1, 2