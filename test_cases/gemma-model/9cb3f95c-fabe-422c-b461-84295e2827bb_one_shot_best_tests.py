import pytest
from source_module import modular_exponential

def test_modular_exponential_basic_case():
    """Test modular_exponential with a standard positive base, exponent, and modulus."""
    # Test: (2^3) % 5 = 8 % 5 = 3
    assert modular_exponential(2, 3, 5) == 3

def test_modular_exponential_large_numbers():
    """Test modular_exponential with larger numbers."""
    # Test: (3^4) % 7 = 81 % 7 = 4
    assert modular_exponential(3, 4, 7) == 4

def test_modular_exponential_exponent_one():
    """Test modular_exponential when the exponent is 1."""
    # Test: (10^1) % 13 = 10
    assert modular_exponential(10, 1, 13) == 10

def test_modular_exponential_exponent_zero():
    """Test modular_exponential when the exponent is 0 (result should be 1, assuming mod > 1)."""
    # Test: (5^0) % 10 = 1 % 10 = 1
    assert modular_exponential(5, 0, 10) == 1

def test_modular_exponential_base_is_multiple_of_modulus():
    """Test modular_exponential when base is a multiple of mod (base % mod should be 0)."""
    # Test: (10 % 5)^3 % 5 = 0^3 % 5 = 0
    assert modular_exponential(10, 3, 5) == 0

def test_modular_exponential_modulus_one():
    """Test modular_exponential when modulus is 1 (result should always be 0)."""
    # Test: (10^5) % 1 = 0
    assert modular_exponential(10, 5, 1) == 0

def test_modular_exponential_large_exponent():
    """Test modular_exponential with a larger exponent."""
    # Test: (2^10) % 100 = 1024 % 100 = 24
    assert modular_exponential(2, 10, 100) == 24

def test_modular_exponential_large_base():
    """Test modular_exponential with a large base."""
    # Test: (100^2) % 17. 100 % 17 = 15. (15^2) % 17 = 225 % 17. 225 = 13*17 + 4. Result is 4.
    assert modular_exponential(100, 2, 17) == 4

def test_modular_exponential_negative_exponent_raises_value_error():
    """Test that a ValueError is raised when the exponent is negative."""
    with pytest.raises(ValueError, match="Exponent must be positive."):
        modular_exponential(2, -1, 5)

def test_modular_exponential_base_reduction():
    """Test that the base is correctly reduced modulo mod initially."""
    # Test: (17^3) % 5. 17 % 5 = 2. (2^3) % 5 = 8 % 5 = 3.
    assert modular_exponential(17, 3, 5) == 3