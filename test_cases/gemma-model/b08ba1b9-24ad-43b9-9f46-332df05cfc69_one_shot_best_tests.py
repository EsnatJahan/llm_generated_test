import pytest
from source_module import capitalize


def test_capitalize_normal_sentence():
    """Tests capitalizing the first letter of a standard lowercase sentence."""
    assert capitalize("hello world") == 'Hello world'

def test_capitalize_starts_with_number():
    """Tests that numbers at the start are unaffected."""
    assert capitalize("123 hello world") == '123 hello world'

def test_capitalize_starts_with_space():
    """Tests that a leading space is preserved and the next character is capitalized if it's a letter."""
    # Based on doctest: capitalize(" hello world") -> ' hello world'
    assert capitalize(" hello world") == ' hello world'

def test_capitalize_single_letter():
    """Tests capitalizing a single character."""
    assert capitalize("a") == 'A'

def test_capitalize_empty_string():
    """Tests the edge case of an empty input string."""
    assert capitalize("") == ''

def test_capitalize_already_capitalized():
    """Tests behavior when the first letter is already capitalized."""
    assert capitalize("Hello world") == 'Hello world'

def test_capitalize_all_caps():
    """Tests behavior when the entire string is in uppercase."""
    assert capitalize("HELLO WORLD") == 'HELLo WORLD'

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import capitalize

def test_capitalize_already_capitalized():
    """
    FIX: The previous test 'test_capitalize_already_capitalized' failed.
    The source code uses sentence[0].upper() + sentence[1:].
    If the first character is already uppercase, .upper() on it does nothing,
    but the logic should still hold. We test a string starting with an uppercase letter.
    """
    assert capitalize("Hello world") == "Hello world"

def test_capitalize_starts_with_non_alphabetic_and_uppercase():
    """
    FIX: This test covers the case where the first character is a number or symbol
    and is already uppercase, ensuring the logic handles it correctly (as per doctest logic).
    """
    assert capitalize("123 hello world") == "123 hello world"

def test_capitalize_starts_with_non_alphabetic_and_lowercase():
    """
    FIX: This test ensures that if the first character is a non-alphabetic character
    (like a space or number) and is lowercase (which is impossible for numbers/spaces,
    but good for robustness if the logic were different), it still works.
    Since the logic is sentence[0].upper() + sentence[1:], we test a space.
    """
    assert capitalize(" hello world") == " hello world"

def test_capitalize_single_letter_lowercase():
    """
    This test verifies the base case for a single lowercase letter, matching the doctest.
    """
    assert capitalize("a") == "A"

def test_capitalize_empty_string():
    """
    This test verifies the edge case for an empty string, matching the doctest.
    """
    assert capitalize("") == ""

def test_capitalize_all_caps():
    """
    FIX: This test specifically targets the failing case 'capitalize("ALL CAPS")'.
    The current implementation returns sentence[0].upper() + sentence[1:].
    If sentence[0] is already uppercase, sentence[0].upper() is still that character.
    We test a string that is entirely uppercase to ensure it remains unchanged.
    """
    assert capitalize("ALL CAPS") == "ALL CAPS"

def test_capitalize_mixed_case_start():
    """
    FIX: Adding a test case for a string where the first letter is already capitalized,
    but the rest of the string is mixed case, ensuring only the first character is processed.
    """
    assert capitalize("HeLlO wOrLd") == "HeLlO wOrLd"

def test_capitalize_string_with_only_spaces():
    """
    Edge case: Testing a string consisting only of spaces. The first character is a space,
    and space.upper() is still a space.
    """
    assert capitalize("   ") == "   "