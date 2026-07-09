import pytest
from source_module import modular_exponential

def test_modular_exponential_basic_case():
    """Test modular_exponential with a simple positive exponent."""
    # Test case: (2^3) % 5 = 8 % 5 = 3
    assert modular_exponential(base=2, exponent=3, mod=5) == 3

def test_modular_exponential_large_numbers():
    """Test modular_exponential with larger base, exponent, and modulus."""
    # Test case: (3^4) % 7 = 81 % 7 = 4
    assert modular_exponential(base=3, exponent=4, mod=7) == 4

def test_modular_exponential_exponent_is_zero():
    """Test modular_exponential when the exponent is 0 (result should be 1)."""
    # Test case: (5^0) % 10 = 1 % 10 = 1
    assert modular_exponential(base=5, exponent=0, mod=10) == 1

def test_modular_exponential_base_is_multiple_of_mod():
    """Test modular_exponential when base is a multiple of mod (base % mod should be 0)."""
    # Test case: (10^3) % 5 = 0
    assert modular_exponential(base=10, exponent=3, mod=5) == 0

def test_modular_exponential_modulus_is_one():
    """Test modular_exponential when modulus is 1 (result should always be 0)."""
    # Test case: (100^5) % 1 = 0
    assert modular_exponential(base=100, exponent=5, mod=1) == 0

def test_modular_exponential_large_exponent():
    """Test modular_exponential with a relatively large exponent."""
    # Test case: (2^10) % 13 = 1024 % 13. 1024 = 78*13 + 10. So, 10
    assert modular_exponential(base=2, exponent=10, mod=13) == 10

def test_modular_exponential_negative_exponent_raises_value_error():
    """Test that a negative exponent raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        modular_exponential(base=2, exponent=-1, mod=5)
    assert "Exponent must be positive." in str(excinfo.value)

def test_modular_exponential_base_reduction():
    """Test that the base is correctly reduced modulo mod initially."""
    # Test case: (12^3) % 5. 12 % 5 = 2. So, (2^3) % 5 = 8 % 5 = 3
    assert modular_exponential(base=12, exponent=3, mod=5) == 3

def test_modular_exponential_large_modulus():
    """Test modular_exponential with a large modulus."""
    # Test case: (3^2) % 100 = 9 % 100 = 9
    assert modular_exponential(base=3, exponent=2, mod=100) == 9