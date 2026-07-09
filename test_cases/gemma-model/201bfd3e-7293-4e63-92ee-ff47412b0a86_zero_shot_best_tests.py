import pytest
from source_module import camel_to_snake_case

def test_camel_to_snake_case_standard_camel_case():
    """Tests conversion of a standard camelCase string."""
    assert camel_to_snake_case("someRandomString") == 'some_random_string'

def test_camel_to_snake_case_pascal_case():
    """Tests conversion of a PascalCase string."""
    # Based on logic: 'SomeRandomStr#ng' -> 'some_random_str_ng'
    assert camel_to_snake_case("SomeRandomStr#ng") == 'some_random_str_ng'

def test_camel_to_snake_case_with_digits_mixed():
    """Tests conversion involving digits interspersed with camel casing."""
    # Based on logic: '123someRandom123String123' -> '123_some_random_123_string_123'
    assert camel_to_snake_case("123someRandom123String123") == '123_some_random_123_string_123'

def test_camel_to_snake_case_with_digits_at_start():
    """Tests conversion where the string starts with digits followed by camel case."""
    # Based on logic: '123SomeRandom123String123' -> '123_some_random_123_string_123'
    assert camel_to_snake_case("123SomeRandom123String123") == '123_some_random_123_string_123'

def test_camel_to_snake_case_only_lowercase():
    """Tests a string that is already entirely lowercase."""
    assert camel_to_snake_case("lowercaseonly") == "lowercaseonly"

def test_camel_to_snake_case_only_uppercase():
    """Tests a string that is entirely uppercase (PascalCase)."""
    # 'HTTPRequest' -> '_h_t_t_p_request' (initial underscore removed)
    assert camel_to_snake_case("HTTPRequest") == 'h_t_t_p_request'

def test_camel_to_snake_case_with_special_characters():
    """Tests handling of non-alphanumeric characters."""
    # Based on logic: 'SomeRandomStr#ng' -> 'some_random_str_ng' (The '#' becomes '_')
    assert camel_to_snake_case("SomeRandomStr#ng") == 'some_random_str_ng'

def test_camel_to_snake_case_with_multiple_special_chars():
    """Tests handling of multiple non-alphanumeric characters."""
    assert camel_to_snake_case("Test_String_2024!") == 'test_string_2024_'

def test_camel_to_snake_case_empty_string():
    """Tests behavior with an empty input string."""
    assert camel_to_snake_case("") == ""

def test_camel_to_snake_case_single_word():
    """Tests conversion of a single word."""
    assert camel_to_snake_case("word") == "word"

def test_camel_to_snake_case_starts_with_uppercase():
    """Tests a string starting with an uppercase letter (PascalCase)."""
    assert camel_to_snake_case("PascalCase") == "pascal_case"

def test_camel_to_snake_case_starts_with_digit():
    """Tests a string starting with a digit."""
    assert camel_to_snake_case("123Test") == "123_test"

def test_camel_to_snake_case_consecutive_uppercase():
    """Tests consecutive uppercase letters (e.g., acronyms)."""
    # 'URLHandler' -> 'u_r_l_handler'
    assert camel_to_snake_case("URLHandler") == 'u_r_l_handler'

def test_camel_to_snake_case_consecutive_lowercase():
    """Tests consecutive lowercase letters."""
    assert camel_to_snake_case("testString") == "test_string"

def test_camel_to_snake_case_mixed_case_and_digits_boundary():
    """Tests boundary condition where a letter follows a digit."""
    # Test case: 'a1B' -> 'a

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import camel_to_snake_case

def test_camel_to_snake_case_invalid_type_raises_value_error():
    """
    FIX: Test the explicit type checking at the beginning of the function.
    The doctest shows that passing an integer raises a ValueError.
    """
    with pytest.raises(ValueError) as excinfo:
        camel_to_snake_case(123)
    
    assert "Expected string as input, found <class 'int'>" in str(excinfo.value)

def test_camel_to_snake_case_standard_camel_case():
    """
    Test case derived from doctest: camelCase transformation.
    """
    assert camel_to_snake_case("someRandomString") == 'some_random_string'

def test_camel_to_snake_case_pascal_case():
    """
    Test case for PascalCase input.
    """
    # Inferring behavior: "SomeRandomString" -> "some_random_string"
    assert camel_to_snake_case("SomeRandomString") == 'some_random_string'

def test_camel_to_snake_case_with_special_characters():
    """
    Test case derived from doctest: Handling special characters.
    """
    assert camel_to_snake_case("SomeRandomStr#ng") == 'some_random_str_ng'

def test_camel_to_snake_case_with_digits_mixed_start():
    """
    Test case derived from doctest: Mixed digits and camel case starting with digits.
    """
    assert camel_to_snake_case("123someRandom123String123") == '123_some_random_123_string_123'

def test_camel_to_snake_case_with_digits_mixed_start_pascal():
    """
    Test case derived from doctest: Mixed digits and PascalCase starting with digits.
    """
    assert camel_to_snake_case("123SomeRandom123String123") == '123_some_random_123_string_123'

def test_camel_to_snake_case_only_lowercase():
    """
    Test case for input that is already lowercase (should remain mostly unchanged, 
    except for potential leading underscore removal).
    """
    assert camel_to_snake_case("lowercaseonly") == "lowercaseonly"

def test_camel_to_snake_case_only_uppercase():
    """
    Test case for input that is entirely uppercase (should convert to snake_case).
    """
    # Based on logic: every uppercase letter gets a preceding underscore and lowercasing.
    assert camel_to_snake_case("UPPERCASE") == "_u_p_p_e_r_c_a_s_e"
    # The code removes the leading underscore if it exists.
    assert camel_to_snake_case("UPPERCASE") == "u_p_p_e_r_c_a_s_e"

def test_camel_to_snake_case_with_consecutive_uppercase():
    """
    Test case to ensure consecutive uppercase letters are handled correctly (e.g., acronyms).
    """
    assert camel_to_snake_case("HTTPRequest") == "h_t_t_p_request"

def test_camel_to_snake_case_with_non_alphanumeric():
    """
    Test case to ensure non-alphanumeric characters are correctly converted to underscores.
    """
    assert camel_to_snake_case("test-string_1") == "test_string_1"

def test_camel_to_snake_case_edge_case_empty_string():
    """
    Test edge case: Empty input string.
    """
    assert camel_to_snake_case("") == ""

def test_camel_to_snake_case_edge_case_starts_with_underscore_after_processing():
    """
    Test edge case: Input that results in a leading underscore which should be stripped.
    This tests the final cleanup logic: `if snake_str[0] == "_": snake_str = snake_str[1:]`
    """
    # Input "A" -> "_a" -> "a" (handled by the final cleanup)