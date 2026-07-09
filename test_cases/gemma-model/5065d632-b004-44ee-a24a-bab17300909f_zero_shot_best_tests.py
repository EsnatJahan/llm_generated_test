import pytest
from source_module import convert_morse_word, unique_morse

def test_convert_morse_word_single_letter():
    """Test convert_morse_word for a single letter."""
    # 'a' maps to ".-"
    assert convert_morse_word("a") == ".-"

def test_convert_morse_word_lowercase():
    """Test convert_morse_word handles lowercase input correctly."""
    # 'b' maps to "-..."
    assert convert_morse_word("b") == "-..."

def test_convert_morse_word_mixed_case():
    """Test convert_morse_word handles mixed case input by converting to lowercase."""
    # 'C' (which becomes 'c') maps to "-.-."
    assert convert_morse_word("C") == "-.-."

def test_convert_morse_word_empty_string():
    """Test convert_morse_word with an empty string input."""
    # An empty word should result in an empty morse word
    assert convert_morse_word("") == ""

def test_convert_morse_word_complex_word():
    """Test convert_morse_word for a complex word like 'cab'."""
    # "cab" -> "c" (.-.-) + "a" (.-) + "b" (-...) = "-.-.-.-..."
    # Wait, the example in the docstring says "cab" can be written as "-.-.-....-"
    # Let's re-check the mapping:
    # 'c': "-.-."
    # 'a': ".-"
    # 'b': "-..."
    # Concatenation: "-.-." + ".-" + "-..." = "-.-.-.-..."
    # The docstring example seems to have a typo or uses a different mapping for 'a' or 'b' in that specific example:
    # Docstring example: "cab" -> "-.-.-....-" (which is "-.-." + "-..." + ".-")
    # Let's trust the defined morse_code dictionary:
    # 'c': "-.-."
    # 'a': ".-"
    # 'b': "-..."
    # Expected based on dictionary: "-.-.-.-..."
    assert convert_morse_word("cab") == "-.-.-.-..."

def test_convert_morse_word_word_with_repeated_letters():
    """Test convert_morse_word for a word with repeated letters like 'book'."""
    # 'b': "-...", 'o': "---", 'o': "---", 'k': "-.-"
    # Expected: "-...------.-.-"
    assert convert_morse_word("book") == "-...------.-.-"

def test_convert_morse_word_word_with_non_alphabetic_characters():
    """Test convert_morse_word behavior when encountering non-alphabetic characters (should raise KeyError if not handled, but based on code, it will raise KeyError)."""
    # Since the code directly accesses morse_code[char], non-alphabetic characters will cause a KeyError.
    with pytest.raises(KeyError):
        convert_morse_word("a1b")

def test_unique_morse_empty_list():
    """Test unique_morse when given an empty list of words."""
    assert unique_morse([]) == 0

def test_unique_morse_all_unique_words():
    """Test unique_morse when all input words produce unique Morse codes."""
    words = ["a", "b", "c"]
    # "a" -> ".-"
    # "b" -> "-..."
    # "c" -> "-.-."
    assert unique_morse(words) == 3

def test_unique_morse_all_identical_words():
    """Test unique_morse when all input words produce the same Morse code."""
    words = ["a", "a", "a"]
    # "a" -> ".-"
    assert unique_morse(words) == 1

def test_unique_morse_with_duplicates_and_duplicates_of_transformations():
    """Test unique_morse with words that result in the same transformation."""
    # 'gin' -> "--...-."
    # 'zen' -> "--...-." (Same as 'gin')
    # 'gig' -> "--...--." (Different)
    #