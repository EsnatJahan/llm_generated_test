import pytest
from source_module import modular_exponential

def test_modular_exponential_power_zero():
    """Test modular_exponential when power is 0, based on doctest."""
    # modular_exponential(5, 0, 10) -> 1
    assert modular_exponential(5, 0, 10) == 1

def test_modular_exponential_standard_case_1():
    """Test a standard modular exponentiation case."""
    # modular_exponential(2, 8, 7) -> 4
    assert modular_exponential(2, 8, 7) == 4

def test_modular_exponential_standard_case_2():
    """Test another standard modular exponentiation case."""
    # Test 3^3 mod 5 = 27 mod 5 = 2
    assert modular_exponential(3, 3, 5) == 2

def test_modular_exponential_negative_power():
    """Test modular_exponential when power is negative, expecting -1 based on implementation."""
    # Implementation returns -1 if power < 0
    assert modular_exponential(3, -2, 9) == -1

def test_modular_exponential_base_modulo():
    """Test case where base is larger than mod, checking base is reduced modulo mod."""
    # 10 mod 3 = 1. 1^5 mod 4 = 1
    assert modular_exponential(10, 5, 4) == 1

def test_modular_exponential_base_is_zero():
    """Test case where base is 0."""
    # 0^5 mod 10 = 0
    assert modular_exponential(0, 5, 10) == 0

def test_modular_exponential_modulus_one():
    """Test case where modulus is 1, result should always be 0."""
    # Any number mod 1 is 0
    assert modular_exponential(100, 50, 1) == 0

def test_modular_exponential_large_numbers():
    """Test with larger inputs to ensure correctness."""
    # 7^3 mod 11 = 343 mod 11. 343 = 31*11 + 2. So result is 2.
    assert modular_exponential(7, 3, 11) == 2

def test_modular_exponential_large_power():
    """Test with a large power."""
    # 2^10 mod 100. 1024 mod 100 = 24
    assert modular_exponential(2, 10, 100) == 24

def test_modular_exponential_large_base_and_mod():
    """Test with larger base and modulus."""
    # 13^2 mod 17 = 169 mod 17. 169 = 9*17 + 16. So result is 16.
    assert modular_exponential(13, 2, 17) == 16

def test_modular_exponential_base_equals_modulus():
    """Test case where base equals modulus (base % mod = 0)."""
    # 10 mod 10 = 0. 0^5 mod 10 = 0
    assert modular_exponential(10, 5, 10) == 0

def test_main_function_output():
    """Test that main function prints the correct result."""
    # main() calls modular_exponential(3, 200, 13)
    # 3^200 mod 13.
    # 3^3 = 27 = 1 mod 13.
    # 3^200 = (3^3)^66 * 3^2 = 1^66 * 9 = 9 mod 13.
    
    # Capture stdout to check the printed value
    with pytest.capture_output(capsys=True):
        from source_module import main
        main()
    
    captured = capsys.readouterr()
    # Expected result is 9
    assert captured.out.strip() == "9"

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import modular_exponential

def test_modular_exponential_base_modulo():
    """
    FIX: This test failed previously. It tests the base modulo operation, ensuring
    that the base is reduced modulo mod before the main loop starts.
    We use inputs where base % mod is not trivial.
    """
    # Test case: base=12, power=3, mod=10. base % mod = 2.
    # Calculation: (2^3) % 10 = 8 % 10 = 8
    assert modular_exponential(12, 3, 10) == 8

def test_modular_exponential_negative_power():
    """
    This test verifies the branch where power < 0, which should return -1 according
    to the implementation logic.
    """
    # FIX: This test was likely failing or missing, ensuring the negative power branch is hit.
    assert modular_exponential(5, -1, 10) == -1

def test_modular_exponential_large_power():
    """
    This test covers a larger power value to ensure the loop handles multiple
    iterations correctly, testing the core modular exponentiation logic.
    """
    # Test case: (3^10) % 13. 3^3 = 27 % 13 = 1. 3^9 = 1. 3^10 = 3.
    # (3^10) % 13 = 3
    assert modular_exponential(3, 10, 13) == 3

def test_modular_exponential_modulus_one():
    """
    This test covers the edge case where mod is 1. Any result modulo 1 must be 0.
    """
    # Test case: (5^10) % 1 = 0
    assert modular_exponential(5, 10, 1) == 0

def test_modular_exponential_base_is_zero():
    """
    This test verifies the case where the base is 0 (and mod > 1).
    0^power % mod should be 0 for power > 0.
    """
    # Test case: (0^5) % 10 = 0
    assert modular_exponential(0, 5, 10) == 0

def test_modular_exponential_power_zero():
    """
    This test verifies the base case where power is 0, which should always return 1
    (as per mathematical definition and doctest).
    """
    # This test is already passing based on the provided context, but kept for completeness.
    assert modular_exponential(5, 0, 10) == 1

def test_modular_exponential_standard_case_1():
    """
    This test verifies one of the standard cases provided in the doctests.
    """
    # Test case: modular_exponential(2, 8, 7) -> 4
    assert modular_exponential(2, 8, 7) == 4

def test_modular_exponential_standard_case_2():
    """
    This test verifies the second standard case provided in the doctests.
    """
    # Test case: modular_exponential(3, -2, 9) -> Based on docstring, this should be handled.
    # The implementation returns -1 for negative power. We test against the implementation's behavior.
    assert modular_exponential(3, -2, 9) == -1

def test_modular_exponential_base_is_zero_mod_one():
    """
    Edge case: Base is 0 and modulus is 1. Result must be 0.
    """
    assert modular_exponential(0, 5, 1) == 0

def test_modular_exponential_large_base_and_mod():
    """
    Test with a large base to ensure the initial base %= mod step works correctly.
    Test case: (100^2) % 17. 100 % 17 = 15. (15^2) % 17 = 225 % 17. 225 = 13*17 + 4. Result is 4.
    """
    assert modular_exponential(100, 2, 17) == 4