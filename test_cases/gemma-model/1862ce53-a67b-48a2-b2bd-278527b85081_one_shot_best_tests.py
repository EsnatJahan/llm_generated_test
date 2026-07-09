import pytest
from source_module import first_unique_char

def test_first_unique_char_example_leetcode():
    """Test case based on the example 'leetcode' -> 0."""
    s = "leetcode"
    assert first_unique_char(s) == 0

def test_first_unique_char_multiple_repeats():
    """Test case where the unique character is in the middle, 'loveleetcode' -> 2."""
    s = "loveleetcode"
    assert first_unique_char(s) == 2

def test_first_unique_char_all_same_characters():
    """Test case where all characters are the same, should return -1."""
    s = "aaaaa"
    assert first_unique_char(s) == -1

def test_first_unique_char_empty_string():
    """Test case for an empty string, should return -1."""
    s = ""
    assert first_unique_char(s) == -1

def test_first_unique_char_single_character():
    """Test case for a single character string, should return 0 (based on len(s) == 1 check)."""
    s = "a"
    assert first_unique_char(s) == 0

def test_first_unique_char_unique_at_start():
    """Test case where the first character is unique."""
    s = "abcde"
    assert first_unique_char(s) == 0

def test_first_unique_char_unique_at_end():
    """Test case where the last character is unique."""
    s = "aabbc"
    assert first_unique_char(s) == 4

def test_first_unique_char_unique_in_middle():
    """Test case where the unique character is in the middle."""
    s = "aabbcde"
    assert first_unique_char(s) == 4

def test_first_unique_char_all_unique():
    """Test case where all characters are unique."""
    s = "abcdefg"
    assert first_unique_char(s) == 0

def test_first_unique_char_with_mixed_case():
    """Test case with mixed case characters (assuming case sensitivity based on implementation)."""
    s = "aAbBcC"
    # 'a' is unique at index 0
    assert first_unique_char(s) == 0

def test_first_unique_char_long_string_with_unique_at_end():
    """Test case with a longer string where the unique character is at the end."""
    s = "aabbccddeeffg"
    assert first_unique_char(s) == 11

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import first_unique_char

def test_first_unique_char_example_leetcode():
    """Test case based on the docstring example: 'leetcode' should return 0."""
    # FIX: Re-testing the provided example to ensure correctness based on logic.
    assert first_unique_char("leetcode") == 0

def test_first_unique_char_loveleetcode():
    """Test case based on the docstring example: 'loveleetcode' should return 2."""
    # FIX: Re-testing the second provided example. 'l' repeats, 'o' repeats, 'v' repeats, 'e' repeats. 'l' is at 0, 'o' at 1, 'v' at 2. 'e' repeats. 'l' is the first unique character if we check the logic carefully.
    # Let's trace "loveleetcode":
    # i=0, s[0]='l'. Not unique (l appears later). ban=['l']
    # i=1, s[1]='o'. Not unique (o appears later). ban=['l', 'o']
    # i=2, s[2]='v'. Unique? s[3:]="eleetcode". 'v' is unique in s[2:]. ban=['l', 'o', 'v']. Return 2.
    assert first_unique_char("loveleetcode") == 2

def test_first_unique_char_all_same_characters():
    """Test case where all characters are the same (e.g., 'aaaa'). Should return -1."""
    # FIX: Testing the case where no unique character exists.
    assert first_unique_char("aaaaa") == -1

def test_first_unique_char_empty_string():
    """Test case for an empty string. Should return -1."""
    # FIX: Testing the edge case of an empty input string.
    assert first_unique_char("") == -1

def test_first_unique_char_single_character():
    """Test case for a single character string. Should return 0, as per the initial check."""
    # FIX: Testing the explicit base case handled by the initial 'if (len(s) == 1): return 0'.
    assert first_unique_char("a") == 0

def test_first_unique_char_unique_at_start():
    """Test case where the first character is unique (e.g., 'aab'). Should return 2 (index of 'b'). Wait, 'aab' -> 'b' is at index 2? No, 'a' is at 0, 'b' is at 2. 'a' is not unique. 'b' is unique in "ab". Index 1. Let's trace 'aab'.
    s="aab"
    i=0, s[0]='a'. Not unique. ban=['a']
    i=1, s[1]='a'. Not unique. ban=['a'] (since 'a' is already in ban)
    i=2, s[2]='b'. Unique in s[2:]. Return 2.
    """
    assert first_unique_char("aab") == 2

def test_first_unique_char_unique_at_end():
    """Test case where the last character is unique (e.g., 'aabbc'). Should return 4 (index of 'c')."""
    # FIX: Testing a case where the unique character is at the end.
    assert first_unique_char("aabbc") == 4

def test_first_unique_char_all_different_characters():
    """Test case where all characters are unique (e.g., 'abcde'). Should return 0."""
    # FIX: Testing the case where every character is unique. The first one should be returned immediately.
    assert first_unique_char("abcde") == 0

def test_first_unique_char_with_mixed_case():
    """Test case with mixed case characters. Should treat case sensitively."""
    # FIX: Testing case sensitivity. 'A' and 'a' are different.
    assert first_unique_char("AaBb") == 0 # 'A' is unique in "AaBb" if we check the logic.
    # Trace "AaBb":
    # i=0, s[0]='A'. Unique in "aBb"? No, 'A' != 'a'. Unique in "aBb" is True. Return 0.
    assert first_unique_char