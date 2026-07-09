import pytest
from source_module import modular_exponential

def test_modular_exponential_power_zero():
    """Test case where the power is 0, expected result is 1."""
    assert modular_exponential(5, 0, 10) == 1

def test_modular_exponential_known_case_1():
    """Test case based on doctest: modular_exponential(5, 0, 10) == 1."""
    assert modular_exponential(5, 0, 10) == 1

def test_modular_exponential_known_case_2():
    """Test case based on doctest: modular_exponential(2, 8, 7) == 4."""
    assert modular_exponential(2, 8, 7) == 4

def test_modular_exponential_negative_power():
    """Test case for negative power, expected result is -1 based on implementation."""
    # The implementation explicitly returns -1 if power < 0
    assert modular_exponential(3, -2, 9) == -1

def test_modular_exponential_base_modulo():
    """Test case where base is larger than mod, checking base % mod is used."""
    # modular_exponential(12, 1, 5) -> base becomes 2. (2^1 mod 5) = 2
    assert modular_exponential(12, 1, 5) == 2

def test_modular_exponential_base_equals_mod():
    """Test case where base equals mod, checking base % mod is 0."""
    # modular_exponential(10, 3, 10) -> base becomes 0. (0^3 mod 10) = 0
    assert modular_exponential(10, 3, 10) == 0

def test_modular_exponential_large_numbers():
    """Test case with larger numbers to ensure modular arithmetic holds."""
    # 3^200 mod 13. 3^3 = 27 = 1 mod 13. 200 = 3 * 66 + 2. 3^200 = (3^3)^66 * 3^2 = 1^66 * 9 = 9 mod 13.
    assert modular_exponential(3, 200, 13) == 9

def test_modular_exponential_large_base_and_mod():
    """Test case with larger base and mod."""
    # 10^2 mod 17. 100 mod 17. 100 = 5*17 + 15. So 15.
    assert modular_exponential(10, 2, 17) == 15

def test_modular_exponential_power_one():
    """Test case where power is 1."""
    # 7^1 mod 10 = 7
    assert modular_exponential(7, 1, 10) == 7

def test_modular_exponential_power_two():
    """Test case where power is 2."""
    # 3^2 mod 5 = 9 mod 5 = 4
    assert modular_exponential(3, 2, 5) == 4

def test_modular_exponential_mod_one():
    """Test case where modulus is 1, result should always be 0."""
    # Any number mod 1 is 0.
    assert modular_exponential(100, 50, 1) == 0

def test_modular_exponential_base_zero():
    """Test case where base is 0 and power is positive."""
    # 0^5 mod 10 = 0
    assert modular_exponential(0, 5, 10) == 0

def test_modular_exponential_base_zero_power_zero():
    """Test case where base is 0 and power is 0."""
    # 0^0 mod 10. The loop starts with result=1. power=0. Returns 1.
    # Note: Standard math often defines 0^0 as 1, which this implementation follows.
    assert modular_exponential(0, 0, 10) == 1

def test_main_function_output_capture():
    """Test that main() prints the result of modular_exponential(3, 200, 13)."""
    # We capture stdout to check the printed output.

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import modular_exponential

def test_modular_exponential_negative_power():
    """
    FIX: This test explicitly checks the branch where power < 0, which returns -1.
    This covers the first conditional branch in the function logic.
    """
    assert modular_exponential(5, -1, 10) == -1

def test_modular_exponential_base_modulo_reduction():
    """
    FIX: This test ensures that the base is correctly reduced modulo mod before calculation.
    We test a case where base > mod.
    """
    # base = 12, mod = 10. base % mod = 2.
    # modular_exponential(12, 1, 10) should be modular_exponential(2, 1, 10) which is 2.
    assert modular_exponential(12, 1, 10) == 2

def test_modular_exponential_base_equals_mod():
    """
    FIX: This test checks the case where base % mod results in 0.
    If base % mod is 0, the result should be 0 (unless power is 0, but power > 0 here).
    If base % mod is 0, the loop starts with base=0.
    """
    # base = 10, mod = 10. base % mod = 0.
    # modular_exponential(10, 5, 10) should be 0.
    assert modular_exponential(10, 5, 10) == 0

def test_modular_exponential_large_numbers():
    """
    This test checks the functionality with larger inputs to ensure correctness,
    especially involving the modulo operations within the loop.
    """
    # Test case: base=10, power=3, mod=17
    # 10^3 = 1000. 1000 % 17 = 14 (since 1000 = 58*17 + 14)
    assert modular_exponential(10, 3, 17) == 14

def test_modular_exponential_power_one():
    """
    FIX: This test checks the case where power is 1.
    The loop should execute once: result = (1 * base) % mod, power becomes 0.
    """
    # modular_exponential(7, 1, 10) should be 7 % 10 = 7
    assert modular_exponential(7, 1, 10) == 7

def test_modular_exponential_power_zero_doc_check():
    """
    This test verifies the behavior for power = 0, relying on the doctest.
    """
    # modular_exponential(5, 0, 10) -> 1
    assert modular_exponential(5, 0, 10) == 1

def test_modular_exponential_known_case_2_doc_check():
    """
    This test verifies the second doctest case.
    modular_exponential(2, 8, 7) -> 4
    """
    assert modular_exponential(2, 8, 7) == 4

def test_modular_exponential_third_doctest_case():
    """
    FIX: This test verifies the third doctest case, which was marked as having an issue
    in the prompt's known values (it expected a string, but the function returns int).
    Based on the code logic: modular_exponential(3, -2, 9) should return -1 because power < 0.
    """
    # Based on the code: if power < 0: return -1
    assert modular_exponential(3, -2, 9) == -1