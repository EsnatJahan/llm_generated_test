import pytest
from source_module import alternative_string_arrange

def test_alternative_string_arrange_first_longer():
    """Test case where the first string is longer than the second string."""
    # Based on doctest: alternative_string_arrange("ABCD", "XY") -> 'AXBYCD'
    assert alternative_string_arrange("ABCD", "XY") == 'AXBYCD'

def test_alternative_string_arrange_second_longer():
    """Test case where the second string is longer than the first string."""
    # Based on doctest: alternative_string_arrange("XY", "ABCD") -> 'XAYBCD'
    assert alternative_string_arrange("XY", "ABCD") == 'XAYBCD'

def test_alternative_string_arrange_different_lengths_short_first():
    """Test case with short strings where the first string is longer."""
    # Based on doctest: alternative_string_arrange("AB", "XYZ") -> 'AXBYZ'
    assert alternative_string_arrange("AB", "XYZ") == 'AXBYZ'

def test_alternative_string_arrange_empty_second_string():
    """Test case where the second string is empty."""
    # Based on doctest: alternative_string_arrange("ABC", "") -> 'ABC'
    assert alternative_string_arrange("ABC", "") == 'ABC'

def test_alternative_string_arrange_empty_first_string():
    """Test case where the first string is empty (boundary condition)."""
    # If first_str="", second_str="ABC": abs_length=3.
    # char_count=0: output_list.append(second_str[0]) -> ['A']
    # char_count=1: output_list.append(second_str[1]) -> ['A', 'B']
    # char_count=2: output_list.append(second_str[2]) -> ['A', 'B', 'C']
    assert alternative_string_arrange("", "ABC") == "ABC"

def test_alternative_string_arrange_both_empty_strings():
    """Test case where both input strings are empty."""
    # If first_str="", second_str="": abs_length=0. Loop does not run.
    assert alternative_string_arrange("", "") == ""

def test_alternative_string_arrange_equal_lengths():
    """Test case where both input strings have equal lengths."""
    # Test case: first="AB", second="CD"
    # char_count=0: append('A'), append('C') -> ['A', 'C']
    # char_count=1: append('B'), append('D') -> ['A', 'C', 'B', 'D']
    assert alternative_string_arrange("AB", "CD") == "ACBD"