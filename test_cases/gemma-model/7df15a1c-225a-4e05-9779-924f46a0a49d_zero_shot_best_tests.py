import pytest
from source_module import hamming_distance

def test_hamming_distance_identical_strings():
    """Test case where both strings are identical, expecting a distance of 0."""
    assert hamming_distance("python", "python") == 0

def test_hamming_distance_known_case_1():
    """Test case based on the provided doctest: hamming_distance("karolin", "kathrin") == 3."""
    assert hamming_distance("karolin", "kathrin") == 3

def test_hamming_distance_known_case_2():
    """Test case based on the provided doctest: hamming_distance("00000", "11111") == 5."""
    assert hamming_distance("00000", "11111") == 5

def test_hamming_distance_different_characters():
    """Test case with differing characters to ensure correct counting."""
    # "abcde" vs "axcye" -> differences at index 1 (b!=x), 3 (d!=y) -> distance 2
    assert hamming_distance("abcde", "axcye") == 2

def test_hamming_distance_all_different():
    """Test case where all characters are different."""
    # "abc" vs "xyz" -> distance 3
    assert hamming_distance("abc", "xyz") == 3

def test_hamming_distance_empty_strings():
    """Test case with two empty strings, expecting a distance of 0."""
    assert hamming_distance("", "") == 0

def test_hamming_distance_single_character():
    """Test case with single character strings, identical."""
    assert hamming_distance("a", "a") == 0

def test_hamming_distance_single_character_different():
    """Test case with single character strings, different."""
    assert hamming_distance("a", "b") == 1

def test_hamming_distance_longer_strings_partial_difference():
    """Test case with longer strings where only one difference exists."""
    # "abcdef" vs "abXdef" -> distance 1
    assert hamming_distance("abcdef", "abXdef") == 1

def test_hamming_distance_longer_strings_multiple_differences():
    """Test case with longer strings having multiple differences."""
    # "abcdef" vs "xyzdef" -> differences at 0, 1, 2 -> distance 3
    assert hamming_distance("abcdef", "xyzdef") == 3

def test_hamming_distance_length_mismatch_raises_value_error():
    """Test case ensuring ValueError is raised when string lengths do not match."""
    with pytest.raises(ValueError) as excinfo:
        hamming_distance("short", "longer_string")
    assert "String lengths must match!" in str(excinfo.value)