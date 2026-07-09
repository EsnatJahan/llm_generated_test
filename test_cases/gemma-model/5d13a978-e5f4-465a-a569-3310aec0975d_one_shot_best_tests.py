import pytest
from source_module import pig_latin

def test_pig_latin_basic_consonant_start():
    """Test pig_latin conversion for a word starting with a consonant cluster."""
    assert pig_latin("pig") == 'igpay'

def test_pig_latin_consonant_start_long_word():
    """Test pig_latin conversion for a longer word starting with a consonant cluster."""
    assert pig_latin("latin") == 'atinlay'

def test_pig_latin_consonant_cluster_middle_break():
    """Test pig_latin conversion where the break occurs after a consonant cluster."""
    assert pig_latin("friends") == 'iendsfray'

def test_pig_latin_vowel_start():
    """Test pig_latin conversion for a word starting with a vowel."""
    # Based on logic: if word[0] in "aeiou": return f"{word}way"
    assert pig_latin("eat") == 'eatway'
    assert pig_latin("are") == 'areway'

def test_pig_latin_vowel_start_long_word():
    """Test pig_latin conversion for a longer word starting with a vowel."""
    assert pig_latin("omelet") == 'omeletway'

def test_pig_latin_mixed_case_input():
    """Test pig_latin handling of mixed-case input by checking lowercasing."""
    # Input is lowercased internally: "Banana" -> "ananabay"
    assert pig_latin("Banana") == 'ananabay'

def test_pig_latin_multiple_vowels_start():
    """Test pig_latin conversion for a word starting with multiple vowels."""
    # Based on logic: if word[0] in "aeiou": return f"{word}way"
    assert pig_latin("aeiou") == 'aeiouway'

def test_pig_latin_word_with_consonant_vowel_transition():
    """Test pig_latin conversion where the break occurs after a consonant followed by a vowel."""
    # "string" -> 'ingstray' (i is the first vowel)
    assert pig_latin("string") == 'ingstray'

def test_pig_latin_word_with_consonant_cluster_and_vowel_in_middle():
    """Test pig_latin conversion for a word like 'banana'."""
    assert pig_latin("banana") == 'ananabay'

def test_pig_latin_word_with_space():
    """Test pig_latin handling of a string containing only a space."""
    assert pig_latin(" ") == ''

def test_pig_latin_empty_string():
    """Test pig_latin handling of an empty string."""
    assert pig_latin("") == ''

def test_pig_latin_none_input():
    """Test pig_latin handling of None input."""
    assert pig_latin(None) == ''

def test_pig_latin_word_with_leading_space():
    """Test pig_latin handling of a string with leading whitespace."""
    # The implementation strips the word first, so " word" should behave like "word"
    assert pig_latin(" word") == 'ordway'

# --- New tests from Iteration 2 ---
from unittest.mock import call
import pytest
from unittest.mock import patch
from source_module import pig_latin

def test_pig_latin_edge_case_empty_string():
    """Test case for an empty string input, which should return an empty string based on the initial check."""
    # FIX: Ensure the explicit check for empty/whitespace strings works correctly.
    assert pig_latin("") == ""

def test_pig_latin_edge_case_whitespace_string():
    """Test case for a string containing only whitespace, which should return an empty string."""
    # FIX: Ensure the explicit check for empty/whitespace strings works correctly.
    assert pig_latin("   ") == ""

def test_pig_latin_edge_case_none_input():
    """Test case for None input, which should return an empty string based on the docstring."""
    # FIX: Ensure the explicit check for empty/whitespace strings works correctly.
    assert pig_latin(None) == ""

def test_pig_latin_vowel_start_simple():
    """Test case for a word starting with a vowel, ensuring it gets 'way' appended."""
    # FIX: This covers the branch where word[0] is in "aeiou".
    assert pig_latin("eat") == "eatway"

def test_pig_latin_vowel_start_long_word():
    """Test case for a longer word starting with a vowel."""
    # FIX: This covers the branch where word[0] is in "aeiou".
    assert pig_latin("apple") == "appleway"

def test_pig_latin_consonant_start_simple():
    """Test case for a simple word starting with a consonant, where the first vowel is found later."""
    # FIX: This tests the main logic path where the loop finds the first vowel.
    assert pig_latin("pig") == "igpay"

def test_pig_latin_consonant_start_long_word():
    """Test case for a longer word starting with a consonant, where the first vowel is found later."""
    # FIX: This tests the main logic path where the loop finds the first vowel.
    assert pig_latin("string") == "ingstray"

def test_pig_latin_consonant_cluster_middle_break():
    """Test case for a word with a consonant cluster followed by a vowel."""
    # FIX: This tests the main logic path where the loop finds the first vowel.
    assert pig_latin("friends") == "iendsfray"

def test_pig_latin_mixed_case_input():
    """Test case to ensure the input is correctly converted to lowercase before processing."""
    # FIX: Ensures the word.lower() call works correctly.
    assert pig_latin("SmIlE") == "ilesmay"

def test_pig_latin_multiple_vowels_start():
    """Test case for a word starting with multiple vowels (should still trigger the first vowel rule)."""
    # FIX: Tests the logic flow when the first character is a vowel.
    assert pig_latin("aeiou") == "aeiouway"

def test_pig_latin_word_with_consonant_start_and_vowel_at_end():
    """Test case for a word starting with a consonant and having the vowel at the very end."""
    # FIX: Tests the logic path where the loop finds the last character as the vowel.
    assert pig_latin("cat") == "catay"