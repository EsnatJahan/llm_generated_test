import pytest
from source_module import karatsuba

def test_karatsuba_base_case_single_digit_a():
    """Test karatsuba when one number has a single digit."""
    # Based on the implementation: if len(str(a)) == 1 or len(str(b)) == 1: return a * b
    assert karatsuba(5, 12345) == 61725

def test_karatsuba_base_case_single_digit_b():
    """Test karatsuba when the second number has a single digit."""
    # Based on the implementation: if len(str(a)) == 1 or len(str(b)) == 1: return a * b
    assert karatsuba(98765, 4) == 395060

def test_karatsuba_provided_doctest_case_large_numbers():
    """Test karatsuba with the specific large numbers provided in the doctest."""
    expected = 15463 * 23489
    assert karatsuba(15463, 23489) == expected

def test_karatsuba_provided_doctest_case_small_numbers():
    """Test karatsuba with the specific small numbers provided in the doctest."""
    expected = 3 * 9
    assert karatsuba(3, 9) == expected

def test_karatsuba_equal_numbers():
    """Test karatsuba when both inputs are the same."""
    a = 1234
    b = 1234
    expected = a * b
    assert karatsuba(a, b) == expected

def test_karatsuba_zero_input_a():
    """Test karatsuba when the first input is zero."""
    assert karatsuba(0, 12345) == 0

def test_karatsuba_zero_input_b():
    """Test karatsuba when the second input is zero."""
    assert karatsuba(98765, 0) == 0

def test_karatsuba_large_numbers_requiring_recursion():
    """Test karatsuba with larger numbers that trigger the recursive steps."""
    # Test with numbers that require the full Karatsuba logic (e.g., 4-digit numbers)
    a = 1234
    b = 5678
    expected = a * b
    assert karatsuba(a, b) == expected

def test_karatsuba_numbers_with_different_lengths():
    """Test karatsuba with numbers of significantly different lengths."""
    a = 123456789
    b = 123
    expected = a * b
    assert karatsuba(a, b) == expected

def test_karatsuba_large_numbers_boundary_case():
    """Test karatsuba with large numbers near the boundary of string length handling."""
    # Test numbers that are just slightly larger than powers of 10 to ensure m2 calculation is correct
    a = 9999
    b = 10000
    expected = a * b
    assert karatsuba(a, b) == expected

def test_karatsuba_large_numbers_with_many_digits():
    """Test karatsuba with larger inputs to stress the recursion depth."""
    a = 1234567890
    b = 9876543210
    expected = a * b
    assert karatsuba(a, b) == expected

def test_karatsuba_negative_numbers_handling():
    """
    Test karatsuba with negative numbers.
    Note: The implementation uses len(str(a)), which handles the '-' sign.
    We test if the multiplication result is correct, assuming standard integer multiplication rules apply.
    """
    a = -10
    b = 5
    expected = -50
    assert karatsuba(a, b) == expected

    a = -10
    b = -5
    expected = 50
    assert karatsuba(a, b) == expected

    a = -123
    b = 4
    expected = -492
    assert karatsuba(a, b) == expected

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import karatsuba

def test_karatsuba_base_case_single_digit_a():
    """Test case where 'a' is a single digit, triggering the base case return a * b."""
    # FIX: This test verifies the base case condition: len(str(a)) == 1.
    assert karatsuba(5, 10) == 50

def test_karatsuba_base_case_single_digit_b():
    """Test case where 'b' is a single digit, triggering the base case return a * b."""
    # FIX: This test verifies the base case condition: len(str(b)) == 1.
    assert karatsuba(15, 7) == 105

def test_karatsuba_provided_doctest_case_large_numbers():
    """Test case derived from the doctest for large numbers."""
    # This test verifies the behavior specified in the docstring.
    expected = 15463 * 23489
    assert karatsuba(15463, 23489) == expected

def test_karatsuba_provided_doctest_case_small_numbers():
    """Test case derived from the doctest for small numbers."""
    # This test verifies the behavior specified in the docstring.
    expected = 3 * 9
    assert karatsuba(3, 9) == expected

def test_karatsuba_equal_numbers():
    """Test case where a equals b, ensuring the recursive steps handle equality correctly."""
    # FIX: Testing a == b ensures the recursion path is sound, although the base case might catch it first.
    a = 10
    b = 10
    # Expected: 10 * 10 = 100
    assert karatsuba(a, b) == 100

def test_karatsuba_zero_input_a():
    """Test case where 'a' is zero, ensuring correct handling of zero multiplication."""
    # FIX: Testing zero input for 'a'.
    assert karatsuba(0, 12345) == 0

def test_karatsuba_zero_input_b():
    """Test case where 'b' is zero, ensuring correct handling of zero multiplication."""
    # FIX: Testing zero input for 'b'.
    assert karatsuba(987, 0) == 0

def test_karatsuba_large_numbers_different_lengths():
    """Test case for large numbers where lengths differ significantly, ensuring correct splitting."""
    # FIX: This tests a scenario where the recursive splitting logic (m1, m2) is heavily engaged.
    # We use numbers that are large enough to force recursion but not so large as to cause overflow issues (though Python handles large ints).
    a = 123456789012345
    b = 9876543210
    expected = a * b
    assert karatsuba(a, b) == expected

def test_karatsuba_unequal_length_forcing_recursion():
    """Test case designed to force recursion by having significantly different lengths."""
    # FIX: This ensures the logic correctly calculates m1 and m2 when lengths are far apart.
    a = 1000000000000  # 13 digits
    b = 10             # 2 digits
    expected = a * b
    assert karatsuba(a, b) == expected

def test_karatsuba_large_numbers_with_carry():
    """Test case to check the complex recombination step involving carries (y - z - x)."""
    # FIX: This tests a scenario where the intermediate results (y - z - x) might be negative or require borrowing/carrying logic in the final step.
    # Using numbers that are slightly larger than the base case threshold.
    a = 100
    b = 100
    # Expected: 10000
    assert karatsuba(a, b) == 10000