import pytest
from source_module import count_binary_substring

def test_example_1():
    """Test case based on Example 1 from the problem description: '00110011' should yield 6."""
    s = "00110011"
    # Expected substrings: "0011", "01", "1100", "10", "0011", and "01". Total 6.
    assert count_binary_substring(s) == 6

def test_example_2():
    """Test case based on Example 2 from the problem description: '10101' should yield 4."""
    s = "10101"
    # Expected substrings: "10", "01", "10", "01". Total 4.
    assert count_binary_substring(s) == 4

def test_empty_string():
    """Test case for an empty input string."""
    s = ""
    # The loop range(1, 0) will be empty. The final calculation will be min(0, 1) = 0.
    assert count_binary_substring(s) == 0

def test_single_character_string():
    """Test case for a single character string."""
    s = "0"
    # Loop range(1, 1) is empty. pre=0, cur=1. Final calculation: min(0, 1) = 0.
    assert count_binary_substring(s) == 0

    s = "1"
    # Loop range(1, 1) is empty. pre=0, cur=1. Final calculation: min(0, 1) = 0.
    assert count_binary_substring(s) == 0

def test_uniform_string_zeros():
    """Test case for a string consisting only of zeros."""
    s = "0000"
    # i=1: s[1]==s[0]. cur=2
    # i=2: s[2]==s[1]. cur=3
    # i=3: s[3]==s[2]. cur=4
    # End loop. pre=0, cur=4. Final calculation: min(0, 4) = 0.
    assert count_binary_substring(s) == 0

def test_uniform_string_ones():
    """Test case for a string consisting only of ones."""
    s = "1111"
    # i=1: s[1]==s[0]. cur=2
    # i=2: s[2]==s[1]. cur=3
    # i=3: s[3]==s[2]. cur=4
    # End loop. pre=0, cur=4. Final calculation: min(0, 4) = 0.
    assert count_binary_substring(s) == 0

def test_alternating_string_simple():
    """Test case for a simple alternating string '1010'."""
    s = "1010"
    # i=1 (0 vs 1): count += min(0, 1) = 0. pre=1, cur=1.
    # i=2 (1 vs 0): count += min(1, 1) = 1. pre=1, cur=1.
    # i=3 (0 vs 1): count += min(1, 1) = 2. pre=1, cur=1.
    # End loop. count += min(1, 1) = 3.
    # Wait, let's trace carefully based on the code logic:
    # s="1010"
    # Initial: cur=1, pre=0, count=0
    # i=1 (s[1]='0', s[0]='1'): Different. count = 0 + min(0, 1) = 0. pre=1, cur=1.
    # i=2 (s[2]='1', s[1]='0'): Different. count = 0 + min(1, 1) = 1. pre=1, cur=1.
    # i=3 (s[3]='0', s[2]='1'): Different. count = 1 + min(1, 1) = 2. pre=1, cur=1.
    # End loop. count = 2 + min(1, 1) =