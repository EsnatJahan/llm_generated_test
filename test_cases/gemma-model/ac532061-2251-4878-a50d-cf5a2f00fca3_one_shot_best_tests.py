from __future__ import annotations
from enum import Enum
import pytest
from source_module import convert_si_prefix, convert_binary_prefix, SIUnit, BinaryUnit

def test_convert_si_prefix_si_unit_giga_to_mega():
    """Test convert_si_prefix with SIUnit.giga as known_prefix and SIUnit.mega as unknown_prefix."""
    # Known: 1, SIUnit.giga (value 9), Unknown: SIUnit.mega (value 6)
    # Calculation: 1 * 10 ** (9 - 6) = 1000
    assert convert_si_prefix(1, SIUnit.giga, SIUnit.mega) == 1000.0

def test_convert_si_prefix_si_unit_mega_to_giga():
    """Test convert_si_prefix with SIUnit.mega as known_prefix and SIUnit.giga as unknown_prefix."""
    # Known: 1, SIUnit.mega (value 6), Unknown: SIUnit.giga (value 9)
    # Calculation: 1 * 10 ** (6 - 9) = 10 ** -3 = 0.001
    assert convert_si_prefix(1, SIUnit.mega, SIUnit.giga) == 0.001

def test_convert_si_prefix_si_unit_kilo_to_kilo():
    """Test convert_si_prefix when both prefixes are the same (kilo to kilo)."""
    # Known: 1, SIUnit.kilo (value 3), Unknown: SIUnit.kilo (value 3)
    # Calculation: 1 * 10 ** (3 - 3) = 10 ** 0 = 1
    assert convert_si_prefix(1, SIUnit.kilo, SIUnit.kilo) == 1.0

def test_convert_si_prefix_string_input_giga_to_mega():
    """Test convert_si_prefix with string inputs 'giga' and 'mega'."""
    # Known: 1, 'giga' (value 9), Unknown: 'mega' (value 6)
    # Calculation: 1 * 10 ** (9 - 6) = 1000
    assert convert_si_prefix(1, 'giga', 'mega') == 1000.0

def test_convert_si_prefix_string_input_giga_to_mega_case_insensitive():
    """Test convert_si_prefix with mixed case string inputs 'gIGa' and 'mEGa'."""
    # Known: 1, 'gIGa' (maps to SIUnit.giga, value 9), Unknown: 'mEGa' (maps to SIUnit.mega, value 6)
    # Calculation: 1 * 10 ** (9 - 6) = 1000
    assert convert_si_prefix(1, 'gIGa', 'mEGa') == 1000.0

def test_convert_si_prefix_float_amount():
    """Test convert_si_prefix with a non-unit float amount."""
    # Known: 5.5, SIUnit.giga (value 9), Unknown: SIUnit.mega (value 6)
    # Calculation: 5.5 * 10 ** (9 - 6) = 5.5 * 1000 = 5500.0
    assert convert_si_prefix(5.5, SIUnit.giga, SIUnit.mega) == 5500.0

def test_convert_si_prefix_negative_exponent():
    """Test convert_si_prefix resulting in a fractional value (negative exponent)."""
    # Known: 1, SIUnit.mega (value 6), Unknown: SIUnit.giga (value 9)
    # Calculation: 1 * 10 ** (6 - 9) = 10 ** -3 = 0.001
    assert convert_si_prefix(1, SIUnit.mega, SIUnit.giga) == 0.001

def test_convert_binary_prefix_binary_unit_giga_to_mega():
    """Test convert_binary_prefix with BinaryUnit.giga as known_prefix and BinaryUnit.mega as unknown_prefix."""
    # Known: 1, BinaryUnit.giga (value 3), Unknown

# --- New tests from Iteration 2 ---
from __future__ import annotations
from enum import Enum
import pytest
from unittest.mock import patch
from source_module import SIUnit, BinaryUnit, convert_si_prefix, convert_binary_prefix

def test_convert_si_prefix_branch_giga_to_mega():
    """
    FIX: Ensure coverage for the branch where known_prefix is SIUnit and unknown_prefix is SIUnit,
    specifically testing the calculation logic for SI units.
    This covers lines 91-95 implicitly by testing the core logic path.
    """
    # Test case derived from doctest: convert_si_prefix(1, SIUnit.giga, SIUnit.mega) == 1000
    result = convert_si_prefix(1, SIUnit.giga, SIUnit.mega)
    assert result == 1000.0

def test_convert_si_prefix_branch_mega_to_giga():
    """
    FIX: Ensure coverage for the branch where known_prefix is SIUnit and unknown_prefix is SIUnit,
    testing the inverse relationship.
    This covers lines 91-95 implicitly by testing the core logic path.
    """
    # Test case derived from doctest: convert_si_prefix(1, SIUnit.mega, SIUnit.giga) == 0.001
    result = convert_si_prefix(1, SIUnit.mega, SIUnit.giga)
    assert result == 0.001

def test_convert_si_prefix_branch_kilo_to_kilo():
    """
    FIX: Ensure coverage for the branch where both prefixes are the same (kilo to kilo).
    This tests the base case where the exponent difference is 0.
    """
    # Test case derived from doctest: convert_si_prefix(1, SIUnit.kilo, SIUnit.kilo) == 1
    result = convert_si_prefix(1, SIUnit.kilo, SIUnit.kilo)
    assert result == 1.0

def test_convert_si_prefix_string_input_giga_to_mega():
    """
    FIX: Ensure coverage for the branch where string inputs are used for SI units,
    testing the conversion logic based on string lookup (lines 40-43).
    This covers the path where known_prefix and unknown_prefix are strings.
    """
    # Test case derived from doctest: convert_si_prefix(1, 'giga', 'mega') == 1000
    result = convert_si_prefix(1, 'giga', 'mega')
    assert result == 1000.0

def test_convert_si_prefix_string_input_giga_to_mega_case_insensitive():
    """
    FIX: Ensure coverage for the branch where string inputs are used for SI units,
    testing case insensitivity for string lookups (lines 40-43).
    This covers the path where known_prefix and unknown_prefix are strings with mixed case.
    """
    # Test case derived from doctest: convert_si_prefix(1, 'gIGa', 'mEGa') == 1000
    result = convert_si_prefix(1, 'gIGa', 'mEGa')
    assert result == 1000.0

def test_convert_si_prefix_float_amount():
    """
    FIX: Ensure coverage for the branch where known_amount is a float, testing the calculation
    with a non-unit amount.
    """
    # Test case derived from general logic: known_amount * (10^(known_prefix.value - unknown_prefix.value))
    result = convert_si_prefix(5.0, SIUnit.giga, SIUnit.mega)
    # 5.0 * 10^(9 - 6) = 5.0 * 10^3 = 5000.0
    assert result == 5000.0

def test_convert_si_prefix_negative_exponent():
    """
    FIX: Ensure coverage for the branch where the exponent results in a negative power (e.g., milli to kilo).
    This tests the calculation logic for negative exponents (lines 91-95).
    """
    # Test case: convert_si_prefix(1, SIUnit.kilo, SIUnit.milli)
    # k=3, m=-3. Exponent = 3 - (-3) = 6. Result