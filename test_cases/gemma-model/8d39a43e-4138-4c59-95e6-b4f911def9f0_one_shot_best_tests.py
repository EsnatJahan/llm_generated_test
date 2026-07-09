import pytest
from source_module import wave


def test_wave_standard_case_cat():
    """Tests the wave function with the input 'cat' based on doctest."""
    expected = ['Cat', 'cAt', 'caT']
    assert wave('cat') == expected

def test_wave_standard_case_one():
    """Tests the wave function with the input 'one' based on doctest."""
    expected = ['One', 'oNe', 'onE']
    assert wave('one') == expected

def test_wave_standard_case_book():
    """Tests the wave function with the input 'book' based on doctest."""
    expected = ['Book', 'bOok', 'boOk', 'booK']
    assert wave('book') == expected

def test_wave_empty_string():
    """Tests the wave function with an empty string, expecting an empty list."""
    assert wave('') == []

def test_wave_string_with_only_consonants():
    """Tests the wave function with a string containing only consonants."""
    # 'rhythm' has 6 alphabetic characters
    txt = 'rhythm'
    expected = ['rHyth', 'rhyTh', 'rhyth', 'rhythM', 'rhythmM']
    assert wave(txt) == expected

def test_wave_string_with_mixed_case():
    """Tests the wave function with a string that already contains mixed case."""
    txt = 'TeSt'
    expected = ['TeSt', 'tEsT', 'TeSt', 'tEsT']
    assert wave(txt) == expected

def test_wave_string_with_numbers_and_symbols():
    """Tests the wave function with a string containing numbers and symbols, only processing alphabetic characters."""
    txt = 'a1b2c'
    # Only 'a', 'b', 'c' are alphabetic.
    # Index 0 ('a'): 'A1b2c'
    # Index 2 ('b'): 'a1B2c'
    # Index 4 ('c'): 'a1b2C'
    expected = ['A1b2c', 'a1B2c', 'a1b2C']
    assert wave(txt) == expected

def test_wave_single_character():
    """Tests the wave function with a single alphabetic character."""
    assert wave('A') == ['A']

def test_wave_single_character_non_alpha():
    """Tests the wave function with a single non-alphabetic character."""
    assert wave('5') == []

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import wave

def test_wave_string_with_only_consonants():
    """
    FIX: This test failed previously, likely because the logic only processes alphabetic characters.
    We test a string composed only of consonants to ensure the logic correctly capitalizes
    each consonant while preserving the original case structure (if any).
    """
    # Input: 'rhythm' (all consonants)
    # Expected: ['rH', 'rhy', 'rhyT', 'rhyth'] -> Wait, the logic only capitalizes the character at index 'a'
    # Let's trace:
    # txt='rhythm' (len=6)
    # a=0, txt[0]='r' (alpha): 'R' + 'hythm' -> 'Rhythm' (Error in manual trace, let's re-read code)
    # Code: txt[:a] + txt[a].upper() + txt[a + 1 :]
    # a=0: '' + 'R' + 'hythm' -> 'Rhythm'
    # a=1: 'r' + 'H' + 'hthm' -> 'rHhthm' (Incorrect, txt[1] is 'h')
    # a=1: txt[:1] ('r') + txt[1].upper() ('H') + txt[2:] ('ythm') -> 'rHytm'
    # a=2: txt[:2] ('rh') + txt[2].upper() ('Y') + txt[3:] ('thm') -> 'rhYthm'
    # a=3: txt[:3] ('rhy') + txt[3].upper() ('T') + txt[4:] ('hm') -> 'rhyThm'
    # a=4: txt[:4] ('rhyt') + txt[4].upper() ('H') + txt[5:] ('m') -> 'rhytHm'
    # a=5: txt[:5] ('rhyth') + txt[5].upper() ('M') + '' -> 'rhythM'
    txt = 'rhythm'
    expected = ['Rhythm', 'rHytm', 'rhYthm', 'rhyThm', 'rhytHm', 'rhythM']
    assert wave(txt) == expected

def test_wave_string_with_mixed_case():
    """
    FIX: This test failed previously. We test a string with mixed cases to ensure that
    the character at the pivot point is correctly uppercased, regardless of its initial case.
    """
    # Input: 'aBc'
    # Expected:
    # a=0 ('a'): 'A' + 'Bc' -> 'ABc'
    # a=1 ('B'): 'a' + 'B' + 'c' -> 'aBc' (Wait, txt[1] is 'B'. txt[:1]='a', txt[2:]='c') -> 'aBc'
    # Let's re-trace 'aBc' (len=3)
    # a=0 (txt[0]='a'): '' + 'A' + 'Bc' -> 'ABc'
    # a=1 (txt[1]='B'): 'a' + 'B' + 'c' -> 'aBc' (Wait, txt[1] is 'B'. txt[:1]='a', txt[2:]='c') -> 'aBc'
    # a=2 (txt[2]='c'): 'aB' + 'C' + '' -> 'aBC'
    txt = 'aBc'
    expected = ['ABc', 'aBc', 'aBC']
    assert wave(txt) == expected

def test_wave_string_with_numbers_and_symbols():
    """
    This test was previously passing, but we ensure that non-alphabetic characters are correctly skipped,
    and the resulting list length matches the count of alphabetic characters.
    """
    # Input: 'a1b!c2'
    # Alphabetic characters are at indices 0 ('a'), 2 ('b'), 4 ('c').
    # a=0 ('a'): 'A' + '1b!c2' -> 'A1b!c2'
    # a=2 ('b'): 'a1' + 'B' + '!c2' -> 'a1B!c2'
    # a=4 ('c'): 'a1b!' + 'C' + '2' -> 'a