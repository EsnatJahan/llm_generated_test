import pytest
from source_module import BoyerMooreSearch

def test_init_initializes_attributes_correctly():
    """Test that the __init__ method correctly sets text and pattern lengths."""
    text = "ABAABA"
    pattern = "AB"
    bms = BoyerMooreSearch(text=text, pattern=pattern)
    assert bms.text == text
    assert bms.pattern == pattern
    assert bms.textLen == 6
    assert bms.patLen == 2

def test_match_in_pattern_char_found_at_end():
    """Test match_in_pattern when the character is found at the last position in the pattern."""
    bms = BoyerMooreSearch(text="ABAABA", pattern="AB")
    # Pattern is "AB". 'B' is at index 1.
    result = bms.match_in_pattern("B")
    assert result == 1

def test_match_in_pattern_char_found_at_start():
    """Test match_in_pattern when the character is found at the first position in the pattern."""
    bms = BoyerMooreSearch(text="ABAABA", pattern="AB")
    # Pattern is "AB". 'A' is at index 0.
    result = bms.match_in_pattern("A")
    assert result == 0

def test_match_in_pattern_char_not_found():
    """Test match_in_pattern when the character is not present in the pattern."""
    bms = BoyerMooreSearch(text="ABAABA", pattern="AB")
    result = bms.match_in_pattern("C")
    assert result == -1

def test_match_in_pattern_longer_pattern():
    """Test match_in_pattern with a longer pattern."""
    bms = BoyerMooreSearch(text="ABCDEFG", pattern="CDEFG")
    # Pattern is "CDEFG". 'G' is at index 3.
    result = bms.match_in_pattern("G")
    assert result == 3

def test_match_in_pattern_empty_pattern_edge_case():
    """Test match_in_pattern with an empty pattern (should handle gracefully, though input constraints might prevent this)."""
    bms = BoyerMooreSearch(text="ABC", pattern="")
    # If pattern is empty, range(patLen - 1, -1, -1) is empty, returns -1.
    result = bms.match_in_pattern("A")
    assert result == -1

def test_mismatch_in_text_known_case():
    """Test mismatch_in_text using the known case from documentation."""
    bms = BoyerMooreSearch(text="ABAABA", pattern="AB")
    # current_pos = 2. Text slice starts at index 2: "AABA"
    # Pattern "AB" compared to "AA" (mismatch at index 1: 'B' != 'A')
    # The mismatch index returned should be current_pos + i, where i is the index in pattern.
    # For current_pos=2, mismatch occurs at pattern index 1 ('B' vs 'A'). Return 2 + 1 = 3.
    result = bms.mismatch_in_text(2)
    assert result == 3

def test_mismatch_in_text_no_mismatch():
    """Test mismatch_in_text when the pattern matches the text block starting at current_pos."""
    bms = BoyerMooreSearch(text="ABAB", pattern="AB")
    # current_pos = 0. Text slice starts at index 0: "ABAB"
    # Pattern "AB" matches text[0:2]. Should return -1.
    result = bms.mismatch_in_text(0)
    assert result == -1

def test_mismatch_in_text_mismatch_at_start():
    """Test mismatch_in_text where the first character mismatches."""
    bms = BoyerMooreSearch(text="XAB", pattern="AB")
    # current_pos = 0. Text slice starts at index 0: "XAB"
    # Mismatch at pattern index 0 ('A' vs 'X'). Return 0 + 0 = 0.
    result = bms.mismatch_in_text(0)
    assert result == 0

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import BoyerMooreSearch

def test_match_in_pattern_char_found_at_end():
    """
    Test case for match_in_pattern where the character is found at the last index of the pattern.
    This covers the successful path in match_in_pattern.
    """
    bms = BoyerMooreSearch(text="ABAABA", pattern="AB")
    # Pattern is "AB". 'B' is at index 1.
    assert bms.match_in_pattern("B") == 1

def test_match_in_pattern_char_found_at_start():
    """
    Test case for match_in_pattern where the character is found at the first index of the pattern.
    This covers the successful path in match_in_pattern.
    """
    bms = BoyerMooreSearch(text="ABAABA", pattern="AB")
    # Pattern is "AB". 'A' is at index 0.
    assert bms.match_in_pattern("A") == 0

def test_match_in_pattern_char_not_found():
    """
    Test case for match_in_pattern where the character is not present in the pattern.
    This covers the return -1 path in match_in_pattern.
    """
    bms = BoyerMooreSearch(text="ABAABA", pattern="AB")
    # 'C' is not in "AB"
    assert bms.match_in_pattern("C") == -1

def test_match_in_pattern_longer_pattern():
    """
    Test case for match_in_pattern with a longer pattern.
    Ensures the reverse iteration logic works correctly.
    """
    bms = BoyerMooreSearch(text="ABCDEFG", pattern="CDEFG")
    # Pattern is "CDEFG". 'G' is at index 3.
    assert bms.match_in_pattern("G") == 3

def test_match_in_pattern_empty_pattern_edge_case():
    """
    Test case for match_in_pattern when the pattern is empty.
    If pattern is empty (patLen=0), range( -1, -1, -1) is empty, should return -1.
    """
    bms = BoyerMooreSearch(text="ABC", pattern="")
    assert bms.match_in_pattern("A") == -1

def test_mismatch_in_text_known_case():
    """
    Test case for mismatch_in_text based on the provided doctest.
    Checks the logic when a mismatch occurs and returns the correct index.
    """
    bms = BoyerMooreSearch(text="ABAABA", pattern="AB")
    # text="ABAABA", pattern="AB" (len=2)
    # current_pos = 2. Text block is "AABA"
    # Comparison:
    # i=1: pattern[1]='B', text[2+1]=text[3]='A'. Mismatch! Return current_pos + i = 2 + 1 = 3.
    assert bms.mismatch_in_text(2) == 3

def test_mismatch_in_text_no_mismatch():
    """
    Test case for mismatch_in_text when the pattern matches the text block entirely.
    Checks the return -1 path in mismatch_in_text.
    """
    bms = BoyerMooreSearch(text="ABAABA", pattern="AB")
    # current_pos = 0. Text block is "AB"
    # i=1: pattern[1]='B', text[0+1]=text[1]='B'. Match.
    # i=0: pattern[0]='A', text[0+0]=text[0]='A'. Match.
    # Loop finishes, returns -1.
    assert bms.mismatch_in_text(0) == -1

def test_bad_character_heuristic_full_match():
    """
    Test case for bad_character_heuristic when the pattern matches at the start (index 0).
    This tests the branch where mismatch_index == -1.
    """
    bms = BoyerMooreSearch(text="ABAABA", pattern="AB")
    # Expected: [0, 3] based on doctest.
    # i=0: text[0:2] = "AB". Match. mismatch_index = -1. positions.append(0).
    #