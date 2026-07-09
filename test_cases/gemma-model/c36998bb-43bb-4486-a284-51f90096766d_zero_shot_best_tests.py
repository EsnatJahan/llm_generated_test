import pytest
from source_module import rabin_karp

def test_rabin_karp_pattern_found_at_start():
    """Test case where the pattern is found at the beginning of the text."""
    pattern = "abc"
    text = "abcde"
    assert rabin_karp(pattern, text) is True

def test_rabin_karp_pattern_found_in_middle():
    """Test case where the pattern is found in the middle of the text."""
    pattern = "bcd"
    text = "axbcdy"
    assert rabin_karp(pattern, text) is True

def test_rabin_karp_pattern_found_at_end():
    """Test case where the pattern is found at the end of the text."""
    pattern = "xyz"
    text = "123xyz"
    assert rabin_karp(pattern, text) is True

def test_rabin_karp_pattern_not_found():
    """Test case where the pattern does not exist in the text."""
    pattern = "xyz"
    text = "abcde"
    assert rabin_karp(pattern, text) is False

def test_rabin_karp_pattern_longer_than_text():
    """Test case where the pattern is longer than the text."""
    pattern = "abcdef"
    text = "abc"
    assert rabin_karp(pattern, text) is False

def test_rabin_karp_empty_pattern():
    """Test case with an empty pattern (should behave based on implementation logic)."""
    # p_len = 0. The loop for p_hash calculation won't run.
    # The second loop range(t_len - 0 + 1) will run.
    # If p_len=0, the logic might lead to unexpected behavior or an error if not handled.
    # Based on the code: p_len=0. p_hash=0. text_hash=0. modulus_power=1.
    # First loop: range(0) -> skips.
    # Second loop: range(t_len + 1).
    # If p_len=0, text[i:i+0] is empty string.
    # If text_hash == p_hash (0 == 0) and "" == "" (True), it should return True immediately if t_len >= 0.
    pattern = ""
    text = "abc"
    # The implementation seems to handle this by checking if text_hash == p_hash (0==0)
    # and text[i:i+0] == "" (which is always true).
    assert rabin_karp(pattern, text) is True

def test_rabin_karp_pattern_equals_text():
    """Test case where the pattern is exactly equal to the text."""
    pattern = "test"
    text = "test"
    assert rabin_karp(pattern, text) is True

def test_rabin_karp_overlapping_matches_true_first_match():
    """Test case with overlapping potential matches where the first one is found."""
    # The implementation returns True on the first match found.
    pattern = "aba"
    text = "ababa"
    assert rabin_karp(pattern, text) is True

def test_rabin_karp_overlapping_matches_false_no_match():
    """Test case with overlapping potential matches where no match occurs."""
    pattern = "abc"
    text = "abxcd"
    assert rabin_karp(pattern, text) is False

def test_rabin_karp_large_alphabet_characters():
    """Test case using characters that result in large ord() values."""
    # Since alphabet_size=256, we test with characters that might push the modulo arithmetic.
    # We use simple ASCII characters for determinism.
    pattern = "A"
    text = "bA"
    assert rabin_karp(pattern, text) is True

def test_rabin_karp_large_text_small_pattern():
    """Test case with a relatively long text and a short pattern."""
    pattern = "123"
    text = "000123999"
    assert rabin_karp(pattern, text) is True