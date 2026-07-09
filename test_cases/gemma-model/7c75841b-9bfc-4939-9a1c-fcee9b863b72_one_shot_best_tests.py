import pytest
from source_module import count_binary_substring

def test_count_binary_substring_example_1():
    """Tests the provided Example 1: Input "00110011" should yield 6."""
    s = "00110011"
    # Expected substrings: "0011", "01", "1100", "10", "0011", and "01". Total 6.
    assert count_binary_substring(s) == 6

def test_count_binary_substring_example_2():
    """Tests the provided Example 2: Input "10101" should yield 4."""
    s = "10101"
    # Expected substrings: "10", "01", "10", "01". Total 4.
    assert count_binary_substring(s) == 4

def test_count_binary_substring_simple_alternating():
    """Tests a simple alternating string like "1010"."""
    s = "1010"
    # Substrings: "10", "01", "10". Total 3.
    assert count_binary_substring(s) == 3

def test_count_binary_substring_uniform_string():
    """Tests a string with only one character type, e.g., "0000"."""
    s = "0000"
    # Expected: 0 (since we need groups of 0s and 1s)
    assert count_binary_substring(s) == 0

def test_count_binary_substring_uniform_string_ones():
    """Tests a string with only ones, e.g., "1111"."""
    s = "1111"
    # Expected: 0
    assert count_binary_substring(s) == 0

def test_count_binary_substring_single_group():
    """Tests a string with one group of 0s followed by one group of 1s, e.g., "0011"."""
    s = "0011"
    # Substrings: "0011", "01". Total 2.
    assert count_binary_substring(s) == 2

def test_count_binary_substring_single_group_reversed():
    """Tests a string with one group of 1s followed by one group of 0s, e.g., "1100"."""
    s = "1100"
    # Substrings: "1100", "10". Total 2.
    assert count_binary_substring(s) == 2

def test_count_binary_substring_mixed_long():
    """Tests a longer mixed string to check accumulation logic."""
    s = "0011001100"
    # Groups: 00 (len 2), 11 (len 2), 00 (len 2), 11 (len 2), 00 (len 2)
    # Expected: 
    # "0011" (1)
    # "1100" (1)
    # "0011" (1)
    # "1100" (1)
    # "0011" (1)
    # Total 5
    assert count_binary_substring(s) == 5

def test_count_binary_substring_complex_case():
    """Tests a more complex sequence to ensure correct counting of overlapping/adjacent groups."""
    s = "10011010"
    # Groups: 1 (1), 00 (2), 11 (2), 0 (1), 1 (1), 0 (1)
    # i=1 (0!=1): count += min(0, 1) = 0. pre=1, cur=1
    # i=2 (0==0): cur=2
    # i=3 (1!=0): count += min(1, 2) = 1. pre=2, cur=1
    # i=4 (1==1): cur=2
    # i=5 (0!=1): count += min(2, 2) = 2. pre=2, cur=1
    # i=6 (1!=0): count += min(2, 1) =