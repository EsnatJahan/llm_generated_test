import pytest
from source_module import lexical_order
from collections.abc import Iterator

def test_lexical_order_max_number_1():
    """Test lexical_order for max_number = 1."""
    expected = [1]
    assert list(lexical_order(1)) == expected

def test_lexical_order_max_number_12():
    """Test lexical_order for max_number = 12, checking against doctest."""
    expected = [1, 10, 11, 12, 2, 3, 4, 5, 6, 7, 8, 9]
    assert list(lexical_order(12)) == expected

def test_lexical_order_max_number_13():
    """Test lexical_order for max_number = 13, checking against doctest."""
    expected_str = '1 10 11 12 13 2 3 4 5 6 7 8 9'
    assert " ".join(map(str, lexical_order(13))) == expected_str

def test_lexical_order_max_number_20():
    """Test lexical_order for max_number = 20, checking against doctest."""
    expected_str = '1 10 11 12 13 14 15 16 17 18 19 2 20 3 4 5 6 7 8 9'
    assert " ".join(map(str, lexical_order(20))) == expected_str

def test_lexical_order_max_number_25():
    """Test lexical_order for max_number = 25, checking against doctest."""
    expected_str = '1 10 11 12 13 14 15 16 17 18 19 2 20 21 22 23 24 25 3 4 5 6 7 8 9'
    assert " ".join(map(str, lexical_order(25))) == expected_str

def test_lexical_order_large_number():
    """Test lexical_order with a moderately large number to ensure correct sequence generation."""
    # We check the structure rather than calculating the full list manually for large N
    result_list = list(lexical_order(50))
    
    # Check if the sequence starts correctly (1, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 2, ...)
    assert result_list[0] == 1
    assert result_list[1] == 10
    assert result_list[2] == 11
    assert result_list[3] == 12
    assert result_list[4] == 13
    assert result_list[5] == 14
    assert result_list[6] == 15
    assert result_list[7] == 16
    assert result_list[8] == 17
    assert result_list[9] == 18
    assert result_list[10] == 19
    assert result_list[11] == 2
    assert result_list[-1] <= 50