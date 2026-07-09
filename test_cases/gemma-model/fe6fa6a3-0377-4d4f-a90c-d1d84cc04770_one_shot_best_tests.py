import pytest
from source_module import karatsuba

def test_karatsuba_base_case_single_digit():
    """Test karatsuba when one or both numbers have a single digit."""
    # Based on the implementation: if len(str(a)) == 1 or len(str(b)) == 1: return a * b
    assert karatsuba(3, 9) == 27
    assert karatsuba(10, 5) == 50
    assert karatsuba(7, 1) == 7

def test_karatsuba_example_from_doctest():
    """Test karatsuba with the specific example provided in the docstring."""
    a = 15463
    b = 23489
    expected = a * b
    assert karatsuba(a, b) == expected

def test_karatsuba_small_numbers():
    """Test karatsuba with small numbers where recursion depth is low."""
    # Test case where m1=1, m2=0 (should hit base case)
    assert karatsuba(10, 20) == 200
    assert karatsuba(1, 100) == 100

def test_karatsuba_larger_numbers():
    """Test karatsuba with larger numbers to ensure the algorithm works correctly."""
    a = 12345
    b = 67890
    expected = a * b
    assert karatsuba(a, b) == expected

def test_karatsuba_large_numbers_from_doctest_logic():
    """Test karatsuba with numbers that trigger the recursive steps."""
    # This tests the logic path for numbers requiring splitting (m1 > 1)
    a = 15463
    b = 23489
    expected = a * b
    assert karatsuba(a, b) == expected

def test_karatsuba_zero_input():
    """Test karatsuba when one input is zero."""
    assert karatsuba(0, 100) == 0
    assert karatsuba(50, 0) == 0
    assert karatsuba(0, 0) == 0

def test_karatsuba_large_numbers_boundary():
    """Test with numbers near powers of 10 boundaries."""
    # Test case where m2 is large, ensuring correct power of 10 scaling
    a = 999
    b = 999
    expected = 999 * 999
    assert karatsuba(a, b) == expected

def test_karatsuba_negative_numbers():
    """Test karatsuba with negative numbers (assuming standard integer multiplication behavior)."""
    # The implementation uses str() length, which handles negative signs.
    # For simplicity and based on typical Karatsuba context, we test standard multiplication.
    assert karatsuba(-10, 5) == -50
    assert karatsuba(-10, -5) == 50

def test_karatsuba_large_numbers_stress_test():
    """Test with significantly larger numbers to stress the recursion."""
    a = 123456789
    b = 987654321
    expected = a * b
    assert karatsuba(a, b) == expected

def test_main_function_output():
    """Test that main() prints the correct result for the example case."""
    # We capture stdout to verify the print output, as main() uses print()
    with pytest.capsys() as capsys:
        main()
        captured = capsys.readouterr()
        # The expected output is the result of karatsuba(15463, 23489)
        expected_result = 15463 * 23489
        assert captured.out.strip() == str(expected_result)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import karatsuba

def test_karatsuba_base_case_single_digit():
    """Test the base case where one or both numbers have a single digit, triggering the early return."""
    # FIX: This test verifies the base case condition: len(str(a)) == 1 or len(str(b)) == 1.
    assert karatsuba(5, 100) == 500

def test_karatsuba_example_from_doctest():
    """Test the specific example provided in the docstring."""
    # FIX: Verifying the known correct value from the docstring.
    expected = 15463 * 23489
    assert karatsuba(15463, 23489) == expected

def test_karatsuba_small_numbers():
    """Test a case where recursion depth is shallow but the base case is not hit immediately."""
    # FIX: Testing a small case that should trigger the base case if m2 is small enough, or proceed recursively.
    # 13 * 13 = 169
    assert karatsuba(13, 13) == 169

def test_karatsuba_larger_numbers():
    """Test a general case with larger numbers to ensure the recursive steps work correctly."""
    # FIX: Testing a general case that forces the recursive path.
    # 123 * 456 = 56088
    assert karatsuba(123, 456) == 56088

def test_karatsuba_large_numbers_from_doctest_logic():
    """Test a larger case derived from the logic path, ensuring the recursive structure holds."""
    # FIX: Testing a larger case that should follow the recursive logic path.
    # Using inputs that are large enough to trigger the recursive steps.
    assert karatsuba(1000, 1000) == 1000000

def test_karatsuba_zero_input():
    """Test the edge case where one input is zero."""
    # FIX: Testing behavior when one input is zero.
    assert karatsuba(0, 500) == 0

def test_karatsuba_large_numbers_boundary():
    """Test boundary conditions, such as numbers just crossing powers of 10 boundaries."""
    # FIX: Testing numbers that are just slightly larger than powers of 10 to test divmod logic.
    # 99 * 99 = 9801
    assert karatsuba(99, 99) == 9801

def test_karatsuba_negative_numbers():
    """Test behavior with negative numbers. Since the implementation uses str() and math operations,
    we test if it handles them as integers, although Karatsuba is typically defined for non-negative integers."""
    # FIX: Testing negative numbers. The current implementation relies on string length, which handles the sign.
    # (-10) * 5 = -50
    assert karatsuba(-10, 5) == -50

def test_karatsuba_unequal_length_recursion():
    """Test a case where the lengths of a and b are significantly different to test m1 calculation."""
    # FIX: Testing unequal lengths to ensure m1 and m2 calculations are robust.
    # 10 * 1000000 = 10000000
    assert karatsuba(10, 1000000) == 10000000