import pytest
from source_module import capitalize

def test_capitalize_standard_sentence():
    """Test capitalizing the first letter of a standard lowercase sentence."""
    assert capitalize("hello world") == 'Hello world'

def test_capitalize_sentence_with_numbers():
    """Test capitalizing a string that starts with numbers."""
    assert capitalize("123 hello world") == '123 hello world'

def test_capitalize_sentence_with_leading_space():
    """Test capitalizing a string that starts with a space."""
    assert capitalize(" hello world") == ' hello world'

def test_capitalize_single_letter():
    """Test capitalizing a single lowercase letter."""
    assert capitalize("a") == 'A'

def test_capitalize_empty_string():
    """Test capitalizing an empty string."""
    assert capitalize("") == ''

def test_capitalize_already_capitalized():
    """Test capitalizing a string that already has a capital letter at the start."""
    # Based on the implementation: sentence[0].upper() + sentence[1:]
    # If sentence[0] is already uppercase, .upper() does nothing, so it should remain unchanged.
    assert capitalize("Hello world") == 'Hello world'

def test_capitalize_already_mixed_case():
    """Test capitalizing a string that starts with an uppercase letter."""
    assert capitalize("World") == 'World'

def test_capitalize_string_with_symbols():
    """Test capitalizing a string starting with a symbol."""
    assert capitalize("$hello") == '$hello'