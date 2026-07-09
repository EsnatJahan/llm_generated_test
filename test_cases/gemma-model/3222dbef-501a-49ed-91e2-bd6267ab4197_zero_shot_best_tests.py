from collections import Counter
import math
from __future__ import annotations
import pytest
from source_module import calculate_prob, analyze_text

def test_analyze_text_simple_text():
    """
    Tests analyze_text with a very short, simple text to check basic counting.
    """
    text = "ab"
    single_char_strings, two_char_strings = analyze_text(text)

    # Expected: text[-1] is 'b'. single_char_strings['b'] = 1
    # text[0] is 'a'. two_char_strings[' a'] = 1
    # Loop runs for i=0: single_char_strings['a'] = 1, two_char_strings['ab'] = 1
    
    assert single_char_strings['b'] == 1
    assert single_char_strings['a'] == 1
    assert two_char_strings[' a'] == 1
    assert two_char_strings['ab'] == 1
    assert len(single_char_strings) == 2
    assert len(two_char_strings) == 2

def test_analyze_text_text_with_space_and_end_char():
    """
    Tests analyze_text with text containing spaces and checking the logic for
    the last character and the first two-character sequence.
    """
    text = " a "
    single_char_strings, two_char_strings = analyze_text(text)

    # text[-1] is ' '. single_char_strings[' '] = 1
    # two_char_strings[" " + text[0]] = two_char_strings[" a"] = 1
    # Loop i=0: single_char_strings[' '] += 1 (now 2), two_char_strings[' a'] += 1 (now 2)
    
    assert single_char_strings[' '] == 2
    assert len(single_char_strings) == 1
    assert two_char_strings[' a'] == 2
    assert len(two_char_strings) == 1

def test_analyze_text_empty_string():
    """
    Tests analyze_text with an empty string.
    """
    text = ""
    single_char_strings, two_char_strings = analyze_text(text)
    
    # text[-1] will raise IndexError if text is empty. We must test based on expected behavior
    # or assume non-empty input based on the implementation structure.
    # Given the implementation: single_char_strings[text[-1]] += 1 will fail for "".
    # We test based on the code's behavior for empty string if it runs, or skip if it crashes.
    # Since the code crashes on text[-1], we test for expected crash or handle based on constraints.
    # Assuming valid inputs based on the problem context, but testing the crash potential:
    with pytest.raises(IndexError):
        analyze_text(text)

def test_calculate_prob_known_case_1():
    """
    Tests calculate_prob against the first doctest example.
    """
    text = ("Behind Winston's back the voice "
            "from the telescreen was still "
            "babbling and the overfulfilment")
    
    # Expected outputs from doctest: 4.0, 6.0, 2.0
    
    # We capture stdout because calculate_prob prints results