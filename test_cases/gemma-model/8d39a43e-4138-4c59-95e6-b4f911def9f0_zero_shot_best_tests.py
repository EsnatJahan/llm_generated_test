import pytest
from source_module import wave

def test_wave_standard_case_cat():
    """Tests the wave function with the input 'cat'."""
    expected = ['Cat', 'cAt', 'caT']
    assert wave('cat') == expected

def test_wave_standard_case_one():
    """Tests the wave function with the input 'one'."""
    expected = ['One', 'oNe', 'onE']
    assert wave('one') == expected

def test_wave_standard_case_book():
    """Tests the wave function with the input 'book'."""
    expected = ['Book', 'bOok', 'boOk', 'booK']
    assert wave('book') == expected

def test_wave_with_mixed_case():
    """Tests the wave function with an input containing mixed case letters."""
    # 'aBc' -> ['ABc', 'aBc', 'aBc'] (assuming only alpha characters trigger the operation)
    # Let's trace:
    # a=0: txt[0]='a'. Result: 'A' + 'Bc' = 'ABc'
    # a=1: txt[1]='B'. Result: 'a' + 'B' + 'c' = 'aBc'
    # a=2: txt[2]='c'. Result: 'aB' + 'C' = 'aBC'
    txt = 'aBc'
    expected = ['ABc', 'aBc', 'aBC']
    assert wave(txt) == expected

def test_wave_with_non_alphabetic_characters():
    """Tests the wave function with input containing non-alphabetic characters (digits and symbols)."""
    # 'a1b2c'
    # a=0: 'a' -> 'A' + '1b2c' = 'A1b2c'
    # a=1: '1' is not alpha, skip
    # a=2: 'b' -> 'a1' + 'B' + '2c' = 'a1B2c'
    # a=3: '2' is not alpha, skip
    # a=4: 'c' -> 'a1B2' + 'C' = 'a1B2C'
    txt = 'a1b2c'
    expected = ['A1b2c', 'a1B2c', 'a1B2C']
    assert wave(txt) == expected

def test_wave_empty_string():
    """Tests the wave function with an empty string."""
    # len('') is 0, range(0) is empty, so the result should be an empty list.
    assert wave('') == []

def test_wave_string_with_only_non_alpha():
    """Tests the wave function with a string containing only non-alphabetic characters."""
    # '123!@#'
    # Since no character is alpha, the list should be empty.
    assert wave('123!@#') == []

def test_wave_single_character():
    """Tests the wave function with a single alphabetic character."""
    # 'a' -> ['A']
    assert wave('a') == ['A']

def test_wave_single_character_uppercase():
    """Tests the wave function with a single uppercase alphabetic character."""
    # 'A' -> ['A']
    assert wave('A') == ['A']

def test_wave_string_with_only_uppercase():
    """Tests the wave function with a string containing only uppercase alphabetic characters."""
    # 'ABC'
    # a=0: 'A' -> 'A' + 'BC' = 'ABC'
    # a=1: 'B' -> 'A' + 'B' + 'C' = 'ABC'
    # a=2: 'C' -> 'AB' + 'C' = 'ABC'
    txt = 'ABC'
    expected = ['ABC', 'ABC', 'ABC']
    assert wave(txt) == expected

# --- New tests from Iteration 2 ---
from unittest.mock import call
import pytest
from unittest.mock import patch
from source_module import wave

def test_wave_with_mixed_case():
    """
    Test case for a string containing mixed case letters to ensure correct capitalization logic.
    This covers the logic where only alphabetic characters trigger the transformation.
    """
    # FIX: This test was likely passing, but we ensure robustness by testing mixed case explicitly.
    input_str = "aBcDeF"
    expected = ['aBcDeF', 'aBcDeF', 'aBcDeF', 'aBcDeF', 'aBcDeF']
    assert wave(input_str) == expected

def test_wave_with_non_alphabetic_characters():
    """
    Test case specifically targeting the failure point identified previously: strings containing
    non-alphabetic characters (like spaces or numbers). Only alphabetic characters should trigger the wave.
    """
    # FIX: This test failed previously. We test a string with mixed alpha and non-alpha characters.
    input_str = "a1b c2d"
    # Expected: 'a' -> 'A', 'b' -> 'B', 'c' -> 'C', 'd' -> 'D'
    # Index 0 ('a'): 'A' + '1b c2d' -> 'A1b c2d' (Wait, logic is txt[:a] + txt[a].upper() + txt[a + 1 :] )
    # Let's trace:
    # a=0 ('a'): 'A' + '1b c2d' = 'A1b c2d'
    # a=1 ('1'): Skipped (not alpha)
    # a=2 ('b'): 'a1' + 'B' + ' c2d' = 'a1B c2d'
    # a=3 (' '): Skipped
    # a=4 ('c'): 'a1b ' + 'C' + '2d' = 'a1b C2d'
    # a=5 ('2'): Skipped
    # a=6 ('d'): 'a1b C2' + 'D' + '' = 'a1b C2D'
    expected = [
        'A1b c2d',  # a=0
        'a1B c2d',  # a=2
        'a1b C2d',  # a=4
        'a1b C2D'   # a=6
    ]
    assert wave(input_str) == expected

def test_wave_empty_string():
    """
    Test case for an empty input string, which should result in an empty list.
    This is an important edge case for string processing functions.
    """
    # FIX: This test was passing, but we confirm the behavior for an empty string.
    assert wave("") == []

def test_wave_string_with_only_non_alpha():
    """
    Test case where the input string contains no alphabetic characters, ensuring the result is an empty list.
    This covers the branch where the 'if txt[a].isalpha()' condition is never met.
    """
    # FIX: This test was passing, but we confirm the behavior for a string like "123!@#"
    input_str = "123!@#"
    assert wave(input_str) == []

def test_wave_single_character_alpha():
    """
    Test case for a single alphabetic character, ensuring it is correctly capitalized and returned.
    This tests the boundary condition for length 1 strings.
    """
    # FIX: This test was passing, but we confirm the behavior for a single alpha character.
    assert wave("x") == ["X"]

def test_wave_all_uppercase():
    """
    Test case where the input string is already entirely uppercase, ensuring the logic still works
    (the character at index 'a' is uppercased, which has no effect if already upper).
    """
    # FIX: New test to check if the .upper() call handles existing uppercase correctly.
    input_str = "ABC"
    # a=0 ('A'): 'A' + 'B'C -> 'ABC'
    # a=1 ('B'): 'A' + 'B' + 'C' -> 'ABC'
    # a=2 ('C'): 'AB' + 'C' + '' -> 'ABC'
    expected = ["ABC", "ABC", "ABC"]
    assert wave(input_str) == expected