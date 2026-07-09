import pytest
from source_module import add_binary

def test_add_binary_example_from_docstring():
    """Test the example provided in the docstring: "11" + "1" should be "100"."""
    a = "11"
    b = "1"
    expected = "100"
    assert add_binary(a, b) == expected

def test_add_binary_simple_addition():
    """Test a simple addition case: "1" + "0"."""
    a = "1"
    b = "0"
    expected = "1"
    assert add_binary(a, b) == expected

def test_add_binary_equal_length():
    """Test addition of two binary strings of equal length: "101" + "010"."""
    a = "101"
    b = "010"
    expected = "111"
    assert add_binary(a, b) == expected

def test_add_binary_result_with_carry():
    """Test addition resulting in a carry propagation: "11" + "1" -> "100" (already covered, but good to re-verify logic path)."""
    a = "11"
    b = "1"
    expected = "100"
    assert add_binary(a, b) == expected

def test_add_binary_longer_strings():
    """Test addition with longer binary strings: "111" + "11"."""
    a = "111"
    b = "11"
    # 111 (7) + 11 (3) = 1000 (8)
    expected = "1000"
    assert add_binary(a, b) == expected

def test_add_binary_addition_with_zeros():
    """Test addition involving multiple zeros: "001" + "010"."""
    a = "001"
    b = "010"
    # 1 + 2 = 3 (11)
    expected = "11"
    assert add_binary(a, b) == expected

def test_add_binary_addition_of_zeros():
    """Test addition of two strings consisting only of zeros: "00" + "0"."""
    a = "00"
    b = "0"
    expected = "0"
    assert add_binary(a, b) == expected

def test_add_binary_empty_string_a():
    """Test case where the first string is empty: "" + "101"."""
    a = ""
    b = "101"
    expected = "101"
    assert add_binary(a, b) == expected

def test_add_binary_empty_string_b():
    """Test case where the second string is empty: "101" + ""."""
    a = "101"
    b = ""
    expected = "101"
    assert add_binary(a, b) == expected

def test_add_binary_both_empty():
    """Test case where both strings are empty: "" + \"\"."""
    a = ""
    b = ""
    expected = ""
    assert add_binary(a, b) == expected

def test_add_binary_large_numbers():
    """Test addition with larger numbers to ensure carry logic holds: "1111" + "1111"."""
    a = "1111"
    b = "1111"
    # 15 + 15 = 30 (11110)
    expected = "11110"
    assert add_binary(a, b) == expected

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import add_binary

def test_add_binary_example_from_docstring():
    """Test the example provided in the docstring: a = "11", b = "1" -> "100"."""
    # FIX: This test should pass based on the docstring example.
    result = add_binary("11", "1")
    assert result == "100"

def test_add_binary_simple_addition():
    """Test a simple addition case where no carry is generated (e.g., "10" + "1")."""
    # FIX: Ensure simple addition works correctly.
    result = add_binary("10", "1")
    assert result == "11"

def test_add_binary_equal_length():
    """Test addition of two binary strings of equal length with carries."""
    # FIX: Test case where both strings are the same length and result in carries.
    result = add_binary("111", "111")
    assert result == "1110"

def test_add_binary_result_with_carry():
    """Test a case that generates a carry in the final step."""
    # FIX: Test a case specifically designed to check the carry propagation logic.
    result = add_binary("1", "1")
    assert result == "10"

def test_add_binary_longer_strings():
    """Test addition with significantly longer strings to check loop termination and carry handling."""
    # FIX: This was previously failing. Test a longer combination.
    a = "10101"
    b = "110"
    # 10101 (21) + 110 (6) = 27 (11011)
    result = add_binary(a, b)
    assert result == "11011"

def test_add_binary_addition_with_zeros():
    """Test addition involving strings containing zeros."""
    # FIX: This was previously failing. Test addition with zeros in inputs.
    result = add_binary("001", "10")
    # 1 + 2 = 3 ("11")
    assert result == "11"

def test_add_binary_addition_of_zeros():
    """Test addition where both inputs are strings of zeros."""
    # FIX: This was previously failing. Test the edge case of adding two zero strings.
    result = add_binary("000", "0")
    assert result == "0"

def test_add_binary_empty_string_a():
    """Test case where the first string is empty."""
    # FIX: This was previously failing due to potential index errors or loop logic failure on empty input.
    result = add_binary("", "101")
    assert result == "101"

def test_add_binary_empty_string_b():
    """Test case where the second string is empty."""
    # FIX: This was previously failing due to potential index errors or loop logic failure on empty input.
    result = add_binary("101", "")
    assert result == "101"

def test_add_binary_both_empty_strings():
    """Test the edge case where both input strings are empty."""
    # FIX: This was previously failing. Test the absolute edge case of two empty strings.
    result = add_binary("", "")
    assert result == ""

def test_add_binary_unequal_length_large_carry():
    """Test addition of unequal length strings resulting in a large carry chain."""
    # FIX: Test a complex unequal length scenario.
    a = "11111"  # 31
    b = "1"      # 1
    # 31 + 1 = 32 ("100000")
    result = add_binary(a, b)
    assert result == "100000"

def test_add_binary_unequal_length_no_final_carry():
    """Test addition of unequal length strings where the final sum does not generate a final carry."""
    # FIX: Test an unequal length case that doesn't result in a final carry.
    a = "1000"  # 8
    b = "1"      # 1
    # 8 + 1 = 9 ("1001")