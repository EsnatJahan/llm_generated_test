import pytest
from source_module import snake_to_camel_case

def test_snake_to_camel_case_default_camel_case():
    """Tests conversion from snake_case to camelCase when use_pascal is False."""
    input_str = "some_random_string"
    expected = 'someRandomString'
    assert snake_to_camel_case(input_str) == expected

def test_snake_to_camel_case_pascal_case():
    """Tests conversion from snake_case to PascalCase when use_pascal is True."""
    input_str = "some_random_string"
    expected = 'SomeRandomString'
    assert snake_to_camel_case(input_str, use_pascal=True) == expected

def test_snake_to_camel_case_with_numbers():
    """Tests conversion with snake_case containing numbers."""
    input_str = "some_random_string_with_numbers_123"
    expected = 'someRandomStringWithNumbers123'
    assert snake_to_camel_case(input_str) == expected

def test_snake_to_camel_case_with_numbers_pascal():
    """Tests conversion with snake_case containing numbers in PascalCase."""
    input_str = "some_random_string_with_numbers_123"
    expected = 'SomeRandomStringWithNumbers123'
    assert snake_to_camel_case(input_str, use_pascal=True) == expected

def test_snake_to_camel_case_empty_string():
    """Tests behavior with an empty input string."""
    # Splitting "" by "_" results in [''].
    # If use_pascal=False: initial_word="", words_to_capitalize=[''], capitalized_words=['']. Result: ""
    assert snake_to_camel_case("") == ""
    assert snake_to_camel_case("", use_pascal=True) == ""

def test_snake_to_camel_case_single_word():
    """Tests conversion when the input is a single word (no underscores)."""
    input_str = "singleword"
    # Splitting "singleword" by "_" results in ['singleword'].
    # If use_pascal=False: initial_word="singleword", words_to_capitalize=[]
    expected = "singleword"
    assert snake_to_camel_case(input_str) == expected
    assert snake_to_camel_case(input_str, use_pascal=True) == "Singleword"

def test_snake_to_camel_case_leading_underscore():
    """Tests behavior when the string starts with an underscore."""
    input_str = "_leading_underscore"
    # Splitting "_leading_underscore" by "_" results in ['', 'leading', 'underscore']
    # If use_pascal=False: initial_word="", words_to_capitalize=['Leading', 'Underscore']. Result: "LeadingUnderscore"
    expected = "LeadingUnderscore"
    assert snake_to_camel_case(input_str) == expected
    assert snake_to_camel_case(input_str, use_pascal=True) == "LeadingUnderscore"

def test_snake_to_camel_case_multiple_underscores():
    """Tests behavior with multiple consecutive underscores."""
    input_str = "double__underscore"
    # Splitting "double__underscore" by "_" results in ['double', '', 'underscore']
    # If use_pascal=False: initial_word="double", words_to_capitalize=['', 'Underscore']. Result: "doubleUnderscore"
    expected = "doubleUnderscore"
    assert snake_to_camel_case(input_str) == expected
    assert snake_to_camel_case(input_str, use_pascal=True) == "DoubleUnderscore"

def test_snake_to_camel_case_invalid_input_type_int():
    """Tests that a ValueError is raised when input_str is an integer."""
    with pytest.raises(ValueError) as excinfo:
        snake_to_camel_case(123)
    assert "Expected string as input, found <class 'int'>" in str(excinfo.value)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import snake_to_camel_case

def test_snake_to_camel_case_empty_string():
    # FIX: This test failed previously. I will test the behavior when the input string is empty.
    # Based on logic: input_str.split("_") on "" yields [''].
    # If use_pascal=False (default): initial_word="", words_to_capitalize=[''], capitalized_words=[''], result = "".join(["", ""]) -> ""
    assert snake_to_camel_case("") == ""

def test_snake_to_camel_case_leading_underscore():
    # FIX: This test failed previously. I will test a string starting with an underscore.
    # Input: "_leading_underscore" -> split('_') -> ['', 'leading', 'underscore']
    # use_pascal=False (default): initial_word="", words_to_capitalize=['', 'leading', 'underscore']
    # capitalized_words: ['', 'Leading', 'Underscore']
    # result: "".join(["", "", "Leading", "Underscore"]) -> "LeadingUnderscore"
    assert snake_to_camel_case("_leading_underscore") == "LeadingUnderscore"

def test_snake_to_camel_case_single_word():
    # This test is likely passing, but I will ensure it covers the base case explicitly.
    # Input: "singleword" -> split('_') -> ['singleword']
    # use_pascal=False: initial_word="singleword", words_to_capitalize=[]
    # result: "singleword"
    assert snake_to_camel_case("singleword") == "singleword"

def test_snake_to_camel_case_with_numbers():
    # This test is likely passing, but I will ensure it covers the documented case.
    # Input: "some_random_string_with_numbers_123"
    # use_pascal=False: initial_word="some", words_to_capitalize=['random', 'string', 'with', 'numbers', '123']
    # capitalized_words: ['Random', 'String', 'With', 'Numbers', '123']
    # result: "someRandomStringWithNumbers123"
    assert snake_to_camel_case("some_random_string_with_numbers_123") == "someRandomStringWithNumbers123"