import pytest
from source_module import bin_to_octal

def test_bin_to_octal_simple_case_from_doctest():
    """Test conversion for a simple binary string based on doctest example."""
    # doctest: bin_to_octal("1111") == '17'
    assert bin_to_octal("1111") == '17'

def test_bin_to_octal_longer_case_from_doctest():
    """Test conversion for a longer binary string based on doctest example."""
    # doctest: bin_to_octal("101010101010011") == '52523'
    assert bin_to_octal("101010101010011") == '52523'

def test_bin_to_octal_empty_string_raises_value_error():
    """Test that an empty string raises a ValueError."""
    with pytest.raises(ValueError, match="Empty string was passed to the function"):
        bin_to_octal("")

def test_bin_to_octal_non_binary_characters_raises_value_error():
    """Test that a string containing non-binary characters raises a ValueError."""
    with pytest.raises(ValueError, match="Non-binary value was passed to the function"):
        bin_to_octal("a-1")

def test_bin_to_octal_invalid_characters_raises_value_error():
    """Test that a string containing characters other than '0' or '1' raises a ValueError."""
    with pytest.raises(ValueError, match="Non-binary value was passed to the function"):
        bin_to_octal("1021")

def test_bin_to_octal_padding_required():
    """Test case requiring padding to a multiple of 3 bits."""
    # Input "101" (length 3) -> Should be '5' (1*4 + 0*2 + 1*1 = 5)
    assert bin_to_octal("101") == '5'

    # Input "11" (length 2) -> Padded to "011" (0*4 + 1*2 + 1*1 = 3)
    assert bin_to_octal("11") == '3'

    # Input "1" (length 1) -> Padded to "001" (0*4 + 0*2 + 1*1 = 1)
    assert bin_to_octal("1") == '1'

    # Input "10" (length 2) -> Padded to "010" (0*4 + 1*2 + 0*1 = 2)
    assert bin_to_octal("10") == '2'

    # Input "111" (length 3) -> Should be '7' (1*4 + 1*2 + 1*1 = 7)
    assert bin_to_octal("111") == '7'

def test_bin_to_octal_large_number():
    """Test conversion with a larger binary string."""
    # Test "111111" (length 6). Groups: "111", "111"
    # "111" -> 7
    # "111" -> 7
    # Expected: '77'
    assert bin_to_octal("111111") == '77'

    # Test "1000000" (length 7). Padded to "001000000" (length 9). Groups: "001", "000", "000"
    # "001" -> 1
    # "000" -> 0
    # "000" -> 0
    # Expected: '100'
    assert bin_to_octal("1000000") == '100'