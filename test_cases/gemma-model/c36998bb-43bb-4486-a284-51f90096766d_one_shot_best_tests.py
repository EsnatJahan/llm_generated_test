import pytest
from source_module import rabin_karp

def test_rabin_karp_pattern_found_at_start():
    """Test case where the pattern is found at the beginning of the text."""
    pattern = "abc"
    text = "abcxyz"
    assert rabin_karp(pattern, text) is True

def test_rabin_karp_pattern_found_in_middle():
    """Test case where the pattern is found in the middle of the text."""
    pattern = "xyz"
    text = "abxyzcd"
    assert rabin_karp(pattern, text) is True

def test_rabin_karp_pattern_found_at_end():
    """Test case where the pattern is found at the end of the text."""
    pattern = "cd"
    text = "abxyzcd"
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

def test_rabin_karp_empty_text():
    """Test case with an empty text string."""
    pattern = "a"
    text = ""
    assert rabin_karp(pattern, text) is False

def test_rabin_karp_empty_pattern():
    """Test case with an empty pattern string. Based on logic, this should likely return False or handle gracefully."""
    # p_len = 0. The loop for p_hash calculation runs 0 times.
    # The main loop range(t_len - 0 + 1) runs t_len + 1 times.
    # If p_len=0, the logic might behave unexpectedly or rely on specific modulo arithmetic.
    # Given the structure, if p_len=0, the first check text[i:i+0] == "" will always be true if text is not empty.
    # Let's test based on the implementation's behavior for p_len=0.
    pattern = ""
    text = "abc"
    # If p_len=0, p_hash=0. text_hash calculation is complex.
    # The implementation seems designed for non-empty patterns. We test the outcome based on the code structure.
    # For p_len=0, the loop for p_hash is skipped. modulus_power remains 1.
    # text_hash calculation: i=0: text_hash = (ord(text[0]) + 0 * alphabet_size) % modulus. i=1: text_hash = (ord(text[1]) + text_hash * alphabet_size) % modulus.
    # The comparison text[i:i+0] == "" is always True.
    # We expect True if text is not empty, as "" is a substring of any text.
    assert rabin_karp(pattern, text) is True

def test_rabin_karp_match_with_repeating_chars():
    """Test case with repeating characters to check hash collision handling (though collision is unlikely with large modulus)."""
    # Using characters that might cause hash interactions
    pattern = "aa"
    text = "aaaa"
    assert rabin_karp(pattern, text) is True

def test_rabin_karp_mismatch_with_same_hash():
    """Test case where hashes match but the actual substring does not (should not happen if logic is perfect, but tests the final check)."""
    # This is hard to engineer reliably without knowing the exact hash function behavior for specific inputs,
    # but we test a case where the initial hash might match but the string doesn't.
    # Since the implementation checks text[i:i + p_len] == pattern, this test primarily ensures the final check works.
    pattern = "ab"
    text = "axb" # Hash might match if 'x' maps similarly, but string check should fail.
    assert rabin_karp(pattern, text) is False