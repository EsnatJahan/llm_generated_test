import pytest
from source_module import bin_to_octal

def test_bin_to_octal_example_1():
    """Tests the conversion for the first doctest example: '1111' to '17'."""
    assert bin_to_octal("1111") == '17'

def test_bin_to_octal_example_2():
    """Tests the conversion for the second doctest example: '101010101010011' to '52523'."""
    assert bin_to_octal("101010101010011") == '52523'

def test_bin_to_octal_empty_string_raises_value_error():
    """Tests that an empty string input raises a ValueError."""
    with pytest.raises(ValueError, match="Empty string was passed to the function"):
        bin_to_octal("")

def test_bin_to_octal_non_binary_characters_raises_value_error():
    """Tests that input containing non-binary characters raises a ValueError."""
    with pytest.raises(ValueError, match="Non-binary value was passed to the function"):
        bin_to_octal("a-1")

def test_bin_to_octal_invalid_characters_raises_value_error():
    """Tests input containing characters other than '0' or '1' raises a ValueError."""
    with pytest.raises(ValueError, match="Non-binary value was passed to the function"):
        bin_to_octal("1021")

def test_bin_to_octal_valid_input_length_not_multiple_of_3():
    """Tests input length that requires padding to be a multiple of 3."""
    # Input length 4. Should be padded to "01111" (length 5) -> "001111" (length 6)
    # "001" -> 1, "111" -> 7. Result: "17"
    assert bin_to_octal("1111") == '17'

def test_bin_to_octal_input_length_multiple_of_3():
    """Tests input length that is already a multiple of 3."""
    # "101010" -> "101" (5), "010" (2), "10" (2) -> Wait, the logic groups by 3 from the start.
    # "101010" -> Groups: "101", "010"
    # "101" (5), "010" (2) -> Octal digits are 0-7. 5 and 2 are valid.
    # 101 (5), 010 (2) -> '52'
    assert bin_to_octal("101010") == '52'

def test_bin_to_octal_input_length_multiple_of_3_large():
    """Tests a longer input that is a multiple of 3."""
    # "111111" -> "111", "111" -> 7, 7. Result: "77"
    assert bin_to_octal("111111") == '77'

def test_bin_to_octal_input_with_zeros():
    """Tests input containing zeros."""
    # "000000" -> "000", "000" -> 0, 0. Result: "00"
    assert bin_to_octal("000000") == '00'

def test_bin_to_octal_input_with_mixed_bits():
    """Tests input with a mix of 0s and 1s."""
    # "100101" -> Padded to "0100101" (Length 7) -> "001", "010", "01" (Wait, logic is complex)
    # Length 6: "100101" -> "100", "101"
    # "100" (4), "101" (5). Result: "45"