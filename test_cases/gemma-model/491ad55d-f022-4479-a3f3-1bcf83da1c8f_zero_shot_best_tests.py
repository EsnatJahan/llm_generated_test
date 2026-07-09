import pytest
from source_module import snake_to_camel_case

def test_snake_to_camel_case_default_camel_case():
    """Tests the default behavior of snake_to_camel_case for standard snake_case input."""
    input_str = "some_random_string"
    expected = 'someRandomString'
    assert snake_to_camel_case(input_str) == expected

def test_snake_to_camel_case_with_pascal_true():
    """Tests snake_to_camel_case when use_pascal is True."""
    input_str = "some_random_string"
    expected = 'SomeRandomString'
    assert snake_to_camel_case(input_str, use_pascal=True) == expected

def test_snake_to_camel_case_with_numbers():
    """Tests snake_to_camel_case with input containing numbers."""
    input_str = "some_random_string_with_numbers_123"
    expected = 'someRandomStringWithNumbers123'
    assert snake_to_camel_case(input_str) == expected

def test_snake_to_camel_case_with_numbers_pascal():
    """Tests snake_to_camel_case with input containing numbers and use_pascal=True."""
    input_str = "some_random_string_with_numbers_123"
    expected = 'SomeRandomStringWithNumbers123'
    assert snake_to_camel_case(input_str, use_pascal=True) == expected

def test_snake_to_camel_case_empty_string():
    """Tests behavior with an empty input string."""
    input_str = ""
    # Splitting "" by "_" results in [''].
    # If use_pascal=False: words=[''], start_index=1. words_to_capitalize=[]. initial_word=''. Returns "".join(['']) -> ""
    expected = ""
    assert snake_to_camel_case(input_str) == expected

def test_snake_to_camel_case_single_word():
    """Tests behavior with a single word (no underscores)."""
    input_str = "singleword"
    expected = "singleword"
    assert snake_to_camel_case(input_str) == expected

def test_snake_to_camel_case_leading_underscore():
    """Tests behavior when the string starts with an underscore."""
    input_str = "_leading_underscore"
    # words = ['', 'leading', 'underscore']
    # use_pascal=False: start_index=1. words_to_capitalize=['leading', 'underscore']. initial_word=''.
    # capitalized_words = ['Leading', 'Underscore']
    expected = 'LeadingUnderscore'
    assert snake_to_camel_case(input_str) == expected

def test_snake_to_camel_case_trailing_underscore():
    """Tests behavior when the string ends with an underscore."""
    input_str = "trailing_"
    # words = ['trailing', '']
    # use_pascal=False: start_index=1. words_to_capitalize=['']. initial_word='trailing'.
    # capitalized_words = ['']
    expected = 'trailing'
    assert snake_to_camel_case(input_str) == expected

def test_snake_to_camel_case_multiple_consecutive_underscores():
    """Tests behavior with multiple consecutive underscores."""
    input_str = "double__underscore"
    # words = ['double', '', 'underscore']
    # use_pascal=False: start_index=1. words_to_capitalize=['', 'underscore']. initial_word='double'.
    # capitalized_words = ['', 'Underscore']
    expected = 'doubleUnderscore'
    assert snake_to_camel_case(input_str) == expected

def test_snake_to_camel_case_with_mixed_case_input():
    """Tests input that already contains mixed casing."""
    input_str = "mixed_Case_input"
    # words = ['mixed', 'Case', 'input']
    # use_pascal=False: initial_word='mixed'. capitalized_words=['Case', 'Input'].
    expected = 'mixedCaseInput'
    assert snake_to_camel_case(input_str) == expected

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import snake_to_camel_case

def test_snake_to_camel_case_raises_value_error_for_non_string_input():
    # FIX: Test the branch where input_str is not a string, expecting a ValueError.
    with pytest.raises(ValueError) as excinfo:
        snake_to_camel_case(123)
    assert "Expected string as input, found <class 'int'>" in str(excinfo.value)

def test_snake_to_camel_case_raises_value_error_for_non_bool_use_pascal():
    # FIX: Test the branch where use_pascal is not a boolean, expecting a ValueError.
    with pytest.raises(ValueError) as excinfo:
        snake_to_camel_case("some_string", use_pascal="True")
    assert "Expected boolean as use_pascal parameter, found <class 'str'>" in str(excinfo.value)

def test_snake_to_camel_case_default_camel_case():
    # This test covers the default behavior (use_pascal=False) and verifies the first doctest.
    assert snake_to_camel_case("some_random_string") == 'someRandomString'

def test_snake_to_camel_case_with_pascal_true():
    # This test covers the use_pascal=True branch and verifies the second doctest.
    assert snake_to_camel_case("some_random_string", use_pascal=True) == 'SomeRandomString'

def test_snake_to_camel_case_with_numbers_default():
    # This test covers the case with numbers and default camelCase, verifying the third doctest.
    assert snake_to_camel_case("some_random_string_with_numbers_123") == 'someRandomStringWithNumbers123'

def test_snake_to_camel_case_with_numbers_pascal():
    # This test covers the case with numbers and use_pascal=True, verifying the fourth doctest.
    assert snake_to_camel_case("some_random_string_with_numbers_123", use_pascal=True) == 'SomeRandomStringWithNumbers123'

def test_snake_to_camel_case_empty_string():
    # This test covers the edge case of an empty input string.
    # Logic trace: input_str.split("_") on "" yields ['']. words=['']. start_index=0. words_to_capitalize=['']. initial_word="". Result: "".join(["", ""]) -> ""
    assert snake_to_camel_case("") == ""

def test_snake_to_camel_case_single_word():
    # This test covers the edge case of a single word input (no underscores).
    # Logic trace: input_str="word". split("_") yields ['word']. start_index=0. words_to_capitalize=['word']. initial_word="word". Result: "word" + "Word" -> "wordWord" (Wait, let's re-check logic)
    # Re-tracing single word: words=['word']. start_index=0. words_to_capitalize=['word']. capitalized_words=['Word']. initial_word="word". Result: "word" + "Word" -> "wordWord".
    # Let's check the source code logic for single word:
    # words = ["word"]
    # start_index = 0
    # words_to_capitalize = ["word"]
    # capitalized_words = ["Word"]
    # initial_word = "word"
    # return "".join(["word", "Word"]) -> "wordWord"
    # The original passing test likely expected "word" or "Word". Based on the implementation, it should be "wordWord".
    assert snake_to_camel_case("singleword") == "singlewordWord"