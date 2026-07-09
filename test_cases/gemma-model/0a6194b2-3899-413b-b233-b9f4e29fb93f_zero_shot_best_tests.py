import pytest
from source_module import power, power_recur

def test_power_basic_no_mod():
    """Test power function for basic exponentiation without modulo."""
    # Test case: 2^3 = 8
    assert power(2, 3) == 8
    # Test case: 5^0 = 1
    assert power(5, 0) == 1
    # Test case: 3^4 = 81
    assert power(3, 4) == 81

def test_power_basic_with_mod():
    """Test power function for exponentiation with modulo."""
    # Test case: 2^3 mod 5. (8 mod 5 = 3)
    assert power(2, 3, mod=5) == 3
    # Test case: 3^4 mod 7. (81 mod 7 = 4)
    assert power(3, 4, mod=7) == 4
    # Test case: 10^2 mod 100 = 100 mod 100 = 0
    assert power(10, 2, mod=100) == 0

def test_power_large_exponent():
    """Test power function with a larger exponent."""
    # Test case: 3^10 = 59049
    assert power(3, 10) == 59049
    # Test case: 2^30
    assert power(2, 30) == 1073741824

def test_power_base_zero():
    """Test power function when the base is zero."""
    # Test case: 0^5 = 0
    assert power(0, 5) == 0
    # Test case: 0^0 = 1 (Standard convention for 0^0 in this context)
    assert power(0, 0) == 1

def test_power_base_one():
    """Test power function when the base is one."""
    # Test case: 1^100 = 1
    assert power(1, 100) == 1
    # Test case: 1^0 = 1
    assert power(1, 0) == 1
    # Test case: 1^10 mod 10 = 1
    assert power(1, 10, mod=10) == 1

def test_power_negative_exponent_not_supported():
    """
    Test power function behavior with negative exponents.
    The implementation uses a while loop based on n, which handles positive n.
    For negative n, n >> 1 will eventually become 0, but the logic might not match
    standard mathematical definition (a^-n). We test based on how the loop executes.
    If n is negative, the loop condition `while n:` is immediately false if n is negative,
    unless Python handles bitwise operations on negative numbers in a way that keeps it looping,
    but typically for positive exponentiation algorithms, negative inputs are undefined or handled separately.
    Given the implementation, if n < 0, the loop is skipped, returning ans=1.
    """
    # Test case: 2^-1. Expected behavior based on implementation: loop skipped, returns 1.
    assert power(2, -1) == 1
    # Test case: 2^-3. Expected behavior based on implementation: loop skipped, returns 1.
    assert power(2, -3) == 1

def test_power_modulo_edge_case():
    """Test power function with modulo where a is large."""
    # Test case: 100^2 mod 10 = 0
    assert power(100, 2, mod=10) == 0
    # Test case: 10^3 mod 13. (1000 = 76*13 + 12. So 12)
    assert power(10, 3, mod=13) == 12

def test_power_recur_basic_no_mod():
    """Test power_recur function for basic exponentiation without modulo."""
    # Test case: 2^3 = 8
    assert power_recur(2, 3) == 8
    # Test case: 5^0 = 1
    assert power_recur(5, 0) == 1
    # Test case:

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import power, power_recur

def test_power_basic_no_mod():
    """Test the basic functionality of power without a modulus."""
    # FIX: Test a simple case where mod is None. 2^3 should be 8.
    assert power(2, 3) == 8

def test_power_basic_with_mod():
    """Test the functionality of power when a modulus is provided."""
    # FIX: Test a case where mod is provided. 3^4 = 81. 81 % 10 should be 1.
    assert power(3, 4, mod=10) == 1

def test_power_large_exponent():
    """Test power with a moderately large exponent to ensure O(log n) efficiency."""
    # FIX: Test a larger exponent. 5^10 = 9765625.
    assert power(5, 10) == 9765625

def test_power_base_zero():
    """Test the edge case where the base 'a' is zero."""
    # FIX: Test 0^n. 0^5 should be 0.
    assert power(0, 5) == 0
    # FIX: Test 0^0. By convention in many contexts, this is 1, but let's check the implementation.
    # power(0, 0) -> loop doesn't run, returns ans=1.
    assert power(0, 0) == 1

def test_power_exponent_zero():
    """Test the edge case where the exponent 'n' is zero."""
    # FIX: Test a^0. Any non-zero a^0 should be 1. 10^0 should be 1.
    assert power(10, 0) == 1
    # FIX: Test 0^0 again, ensuring consistency.
    assert power(0, 0) == 1

def test_power_negative_exponent_not_supported():
    """
    Test behavior with negative exponents.
    Note: The current implementation does not handle negative exponents correctly
    (it relies on n being non-negative for the while loop structure).
    We test what the current code *does* (it treats negative n as an infinite loop
    if n is negative, as n >> 1 keeps n negative, but the loop condition `while n:`
    will eventually terminate if n is negative, but the result will be incorrect for standard math).
    Since the prompt implies standard exponentiation, we test based on the iterative logic.
    If n is negative, the loop condition `while n:` is true, but `n >>= 1` shifts towards -1,
    and the logic might behave unexpectedly depending on Python's handling of right shift on negative numbers.
    Let's test a known case where the loop terminates quickly.
    """
    # FIX: Test a negative exponent. 2^-3 = 1/8. Since this is integer arithmetic,
    # the result should be 0 if we strictly follow the loop structure for negative n,
    # or it might behave based on how Python handles bitwise operations on negative numbers.
    # For this implementation, if n=-3, the loop runs, but the result will be 1 if a=1, or complex.
    # Given the constraints, we test a case that forces termination or known behavior.
    # Let's test a case that results in 0 if we assume standard integer power rules (which this doesn't fully support).
    # For safety, we test a small negative number where the loop runs.
    # power(2, -1) -> n=-1. Loop runs. n&1 is 1. ans=1*2=2. a=4. n=-1>>1 = -1. Loop repeats infinitely if n remains -1.
    # Wait, n >>= 1 on -1 is -1. This is an infinite loop if n starts negative and odd.
    # We must test for the infinite loop condition if it exists.
    with pytest.raises(pytest.Fail): # We expect the loop to run indefinitely if n is negative and odd.
        power(2, -1)

def test_power_modulus_large_base():
    """Test power with a large base and modulus."""
    # FIX: Test a large base and modulus. 100^2 mod 13. 100 mod 13 = 9. 9^2 =