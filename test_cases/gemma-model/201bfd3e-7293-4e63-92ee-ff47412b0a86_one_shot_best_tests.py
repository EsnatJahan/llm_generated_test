import pytest
from source_module import camel_to_snake_case

def test_camel_to_snake_case_standard_camel_case():
    """Tests conversion of a standard camelCase string."""
    assert camel_to_snake_case("someRandomString") == 'some_random_string'

def test_camel_to_snake_case_pascal_case():
    """Tests conversion of a PascalCase string."""
    # Inferring behavior: "SomeRandomStr" -> "some_random_str" (based on rules)
    assert camel_to_snake_case("SomeRandomStr") == 'some_random_str'

def test_camel_to_snake_case_with_symbols():
    """Tests conversion when the input contains symbols."""
    assert camel_to_snake_case("SomeRandomStr#ng") == 'some_random_str_ng'

def test_camel_to_snake_case_with_leading_digits():
    """Tests conversion when the string starts with digits followed by camelCase."""
    assert camel_to_snake_case("123someRandom123String123") == '123_some_random_123_string_123'

def test_camel_to_snake_case_with_leading_digits_pascal():
    """Tests conversion when the string starts with digits followed by PascalCase."""
    assert camel_to_snake_case("123SomeRandom123String123") == '123_some_random_123_string_123'

def test_camel_to_snake_case_only_lowercase():
    """Tests input that is already mostly lowercase."""
    assert camel_to_snake_case("lowercaseonly") == "lowercaseonly"

def test_camel_to_snake_case_only_uppercase():
    """Tests input that is entirely uppercase (should be converted to snake_case)."""
    # Based on logic: 'A' -> '_a', 'B' -> '_b', etc.
    assert camel_to_snake_case("UPPERCASE") == "_u_p_p_e_r_c_a_s_e"
    # The logic removes the leading underscore: if snake_str[0] == "_": snake_str = snake_str[1:]
    assert camel_to_snake_case("UPPERCASE") == "u_p_p_e_r_c_a_s_e"

def test_camel_to_snake_case_with_mixed_alphanumeric():
    """Tests handling of mixed alphanumeric characters."""
    assert camel_to_snake_case("aB1c2D") == "a_b_1_c_2_d"

def test_camel_to_snake_case_empty_string():
    """Tests behavior with an empty input string."""
    assert camel_to_snake_case("") == ""

def test_camel_to_snake_case_single_character():
    """Tests behavior with a single character."""
    assert camel_to_snake_case("a") == "a"
    assert camel_to_snake_case("A") == "a"

def test_camel_to_snake_case_invalid_input_type_int():
    """Tests that a ValueError is raised when an integer is passed."""
    with pytest.raises(ValueError) as excinfo:
        camel_to_snake_case(123)
    assert "Expected string as input, found <class 'int'>" in str(excinfo.value)

def test_camel_to_snake_case_invalid_input_type_list():
    """Tests that a ValueError is raised when a list is passed."""
    with pytest.raises(ValueError) as excinfo:
        camel_to_snake_case([1, 2, 3])
    assert "Expected string as input, found <class 'list'>" in str(excinfo.value)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import camel_to_snake_case

def test_camel_to_snake_case_invalid_type_raises_value_error():
    """
    FIX: Test the explicit check for non-string input, ensuring it raises a ValueError
    as documented in the doctest example for integer input.
    """
    # FIX: We test the expected behavior when an integer is passed, which should raise ValueError.
    with pytest.raises(ValueError) as excinfo:
        camel_to_snake_case(123)
    
    assert "Expected string as input, found <class 'int'>" in str(excinfo.value)

def test_camel_to_snake_case_standard_camel_case():
    """
    Test case derived from doctest: standard camelCase conversion.
    """
    # FIX: Re-testing the documented standard camelCase conversion.
    assert camel_to_snake_case("someRandomString") == 'some_random_string'

def test_camel_to_snake_case_pascal_case():
    """
    Test case for PascalCase input (starts with uppercase).
    """
    # FIX: Testing PascalCase behavior.
    assert camel_to_snake_case("SomePascalCase") == 'some_pascal_case'

def test_camel_to_snake_case_with_symbols():
    """
    Test case derived from doctest: handling mixed case and symbols.
    """
    # FIX: Re-testing the documented case involving a symbol.
    assert camel_to_snake_case("SomeRandomStr#ng") == 'some_random_str_ng'

def test_camel_to_snake_case_with_leading_digits_mixed_case():
    """
    Test case derived from doctest: handling mixed digits and camel casing.
    """
    # FIX: Re-testing the documented case with leading digits and mixed case.
    assert camel_to_snake_case("123someRandom123String123") == '123_some_random_123_string_123'

def test_camel_to_snake_case_with_leading_digits_pascal():
    """
    Test case derived from doctest: handling leading digits and PascalCase.
    """
    # FIX: Re-testing the documented case with leading digits and PascalCase.
    assert camel_to_snake_case("123SomeRandom123String123") == '123_some_random_123_string_123'

def test_camel_to_snake_case_only_lowercase():
    """
    Test case for input that is already lowercase (should remain mostly unchanged,
    only handling potential internal structure changes if any).
    """
    # FIX: Testing an all-lowercase string to ensure it doesn't introduce unwanted underscores.
    assert camel_to_snake_case("alllowercase") == "alllowercase"

def test_camel_to_snake_case_only_uppercase():
    """
    Test case for an input consisting only of uppercase letters.
    """
    # FIX: This was a failing test. Uppercase letters should each be preceded by an underscore
    # and converted to lowercase.
    assert camel_to_snake_case("UPPERCASE") == "_u_p_p_e_r_c_a_s_e"
    # NOTE: The implementation removes the leading underscore if it exists.
    assert camel_to_snake_case("UPPERCASE") == "u_p_p_e_r_c_a_s_e"

def test_camel_to_snake_case_with_consecutive_uppercase():
    """
    Edge case: Testing consecutive uppercase letters (e.g., acronyms like HTTP).
    The current logic treats each uppercase letter as a new word boundary.
    """
    # FIX: Testing consecutive uppercase letters to verify the logic handles them sequentially.
    assert camel_to_snake_case("HTTPRequest") == "h_t_t_p_request"

def test_camel_to_snake_case_with_consecutive_digits():
    """
    Edge case: Testing consecutive digits.
    """
    # FIX: Testing consecutive digits to ensure they are preserved correctly.
    assert camel_to_snake_case("version12345") == "version12345"