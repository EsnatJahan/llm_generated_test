import pytest
from source_module import convert_morse_word, unique_morse

def test_convert_morse_word_single_letter():
    """Test convert_morse_word for a single letter."""
    # 'a' maps to ".-"
    assert convert_morse_word("a") == ".-"

def test_convert_morse_word_multiple_letters():
    """Test convert_morse_word for a word composed of multiple letters."""
    # "cab" -> "c" (.-.-) + "a" (.-) + "b" (-...) = "-.-.-.-..."
    # Wait, checking the example: "cab" can be written as "-.-.-....-"
    # 'c': "-.-."
    # 'a': ".-"
    # 'b': "-..."
    # Concatenation: "-.-." + ".-" + "-..." = "-.-.-.-..."
    # Let's re-verify the example provided in the docstring: "cab" -> "-.-.-....-"
    # 'c': "-.-."
    # 'a': ".-"
    # 'b': "-..."
    # The example seems to imply 'a' is "....", which is 'h'. Let's stick to the defined map.
    # Based on the map: 'c' (.-.-) + 'a' (.-) + 'b' (-...) = "-.-.-.-..."
    assert convert_morse_word("cab") == "-.-.-.-..."

def test_convert_morse_word_mixed_case():
    """Test convert_morse_word handles mixed-case input by converting to lowercase."""
    # 'A' should map to 'a' -> ".-"
    assert convert_morse_word("Ab") == ".-..."

def test_convert_morse_word_empty_string():
    """Test convert_morse_word with an empty string."""
    assert convert_morse_word("") == ""

def test_convert_morse_word_non_alphabetic():
    """Test convert_morse_word with non-alphabetic characters (should raise KeyError if not handled, but based on implementation it will raise)."""
    # Since the implementation relies on morse_code[char], non-alphabetic chars will raise KeyError.
    with pytest.raises(KeyError):
        convert_morse_word("a1b")

def test_unique_morse_no_duplicates():
    """Test unique_morse when all input words result in unique Morse codes."""
    words = ["a", "b", "c"]
    # "a" -> ".-", "b" -> "-...", "c" -> "-.-."
    assert unique_morse(words) == 3

def test_unique_morse_all_duplicates():
    """Test unique_morse when all input words result in the same Morse code."""
    words = ["a", "a", "a"]
    # "a" -> ".-"
    assert unique_morse(words) == 1

def test_unique_morse_mixed_duplicates():
    """Test unique_morse with a mix of unique and duplicate transformations."""
    # "gin" -> "g"(--.) + "i"(--) + "n"(-.) = "--...-."
    # "zen" -> "z"(--..) + "e"(".") + "n"(-.) = "--..-."
    # "gig" -> "g"(--.) + "i"(--) + "g"(--.) = "--...--."
    # "msg" -> "m"(--) + "s"("...") + "g"(--.) = "--...--."
    words = ["gin", "zen", "gig", "msg"]
    # Expected unique transformations: "--...-." and "--...--." (Count = 2)
    assert unique_morse(words) == 2

def test_unique_morse_empty_list():
    """Test unique_morse with an empty list of words."""
    words = []
    assert unique_morse(words) == 0

def test_unique_morse_case_insensitivity():
    """Test unique_morse handles case insensitivity correctly."""
    # "A" -> ".-", "a" -> ".-"
    words = ["A", "a"]
    assert unique_morse(words) == 1

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import *

def test_convert_morse_word_single_letter():
    """Test convert_morse_word with a single letter."""
    # FIX: Ensure basic conversion works for a single letter. 'a' should be '.-'.
    assert convert_morse_word("a") == ".-"

def test_convert_morse_word_multiple_letters():
    """Test convert_morse_word with multiple letters."""
    # FIX: This test failed previously. Test a known sequence like "hi" (.... ..)
    assert convert_morse_word("hi") == "......"

def test_convert_morse_word_mixed_case():
    """Test convert_morse_word handles mixed case input correctly by converting to lower case."""
    # FIX: This test failed previously. Test "Ab" which should be ".-" + "-..."
    assert convert_morse_word("Ab") == ".- -..."

def test_convert_morse_word_empty_string():
    """Test convert_morse_word with an empty string."""
    # This test was passing, but kept for completeness as an edge case.
    assert convert_morse_word("") == ""

def test_convert_morse_word_non_alphabetic():
    """Test convert_morse_word handles non-alphabetic characters by ignoring them (since they won't be in morse_code)."""
    # FIX: The original code will raise a KeyError if a character is not in morse_code.
    # Based on the implementation (morse_word = morse_word + morse_code[char]), it will crash.
    # We must test what happens. If we assume the input only contains letters based on the problem description,
    # we test a character that is NOT a letter to see the failure mode, or ensure it handles it gracefully if possible.
    # Since the source code doesn't handle KeyError, we test the expected failure if we pass a symbol.
    with pytest.raises(KeyError):
        convert_morse_word("a!")

def test_unique_morse_no_duplicates():
    """Test unique_morse when all input words result in unique Morse codes."""
    # This test was passing, kept for coverage.
    words = ["a", "b", "c"]
    # Expected: convert_morse_word("a")=".-", convert_morse_word("b")="-...", convert_morse_word("c")="-.-."
    assert unique_morse(words) == 3

def test_unique_morse_all_duplicates():
    """Test unique_morse when all input words result in the same Morse code."""
    # This test was passing, kept for coverage.
    words = ["a", "a", "a"]
    # Expected: Only one unique transformation: ".-"
    assert unique_morse(words) == 1

def test_unique_morse_mixed_duplicates():
    """Test unique_morse with a mix of unique and duplicate transformations."""
    # FIX: This test was failing previously. Using the example from the docstring logic.
    # "gin" -> "--...-."
    # "zen" -> "--...-." (Duplicate)
    # "gig" -> "--...--." (Unique)
    # "msg" -> "--...--." (Duplicate of "gig")
    words = ["gin", "zen", "gig", "msg"]
    # Expected unique transformations: "--...-." and "--...--." (Count = 2)
    assert unique_morse(words) == 2

def test_unique_morse_empty_list():
    """Test unique_morse with an empty list of words."""
    # Edge case: Empty input list should result in 0 unique transformations.
    assert unique_morse([]) == 0

def test_unique_morse_with_empty_string_word():
    """Test unique_morse when the input list contains an empty string."""
    # Edge case: convert_morse_word("") returns "". If multiple empty strings exist, they count as one unique transformation ("").
    words = ["a", "", ""]
    # "a" -> ".-", "" -> "", "" -> ""
    # Unique transformations: ".-" and "" (Count = 2)
    assert unique_morse(words) == 2