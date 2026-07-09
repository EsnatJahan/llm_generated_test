from __future__ import annotations
import pytest
from source_module import SIUnit, BinaryUnit, convert_si_prefix, convert_binary_prefix

def test_convert_si_prefix_si_unit_giga_to_mega():
    """Test convert_si_prefix when known_prefix and unknown_prefix are SIUnit enums (giga to mega)."""
    # Expected: 1000 (from doctest/known values)
    result = convert_si_prefix(1, SIUnit.giga, SIUnit.mega)
    assert result == 1000.0

def test_convert_si_prefix_si_unit_mega_to_giga():
    """Test convert_si_prefix when known_prefix and unknown_prefix are SIUnit enums (mega to giga)."""
    # Expected: 0.001 (from doctest/known values)
    result = convert_si_prefix(1, SIUnit.mega, SIUnit.giga)
    assert result == 0.001

def test_convert_si_prefix_si_unit_kilo_to_kilo():
    """Test convert_si_prefix when both prefixes are the same (kilo to kilo)."""
    # Expected: 1 (from doctest/known values)
    result = convert_si_prefix(1, SIUnit.kilo, SIUnit.kilo)
    assert result == 1.0

def test_convert_si_prefix_si_unit_string_giga_to_mega():
    """Test convert_si_prefix when string prefixes are used (giga to mega)."""
    # Expected: 1000 (from doctest/known values)
    result = convert_si_prefix(1, 'giga', 'mega')
    assert result == 1000.0

def test_convert_si_prefix_si_unit_string_mixed_case_giga_to_mega():
    """Test convert_si_prefix when string prefixes have mixed casing (gIGa to mEGa)."""
    # Expected: 1000 (from doctest/known values)
    result = convert_si_prefix(1, 'gIGa', 'mEGa')
    assert result == 1000.0

def test_convert_si_prefix_float_input():
    """Test convert_si_prefix with a float input amount."""
    # Test case: 2 * 1000 = 2000
    result = convert_si_prefix(2.5, SIUnit.giga, SIUnit.mega)
    assert result == 2500.0

def test_convert_si_prefix_si_unit_large_to_small():
    """Test convert_si_prefix with a larger prefix to a smaller prefix (tera to kilo)."""
    # SIUnit.tera.value = 12, SIUnit.kilo.value = 3. Difference = 9. 10^9
    # Expected: 1 * 10^(12 - 3) = 10^9
    result = convert_si_prefix(1, SIUnit.tera, SIUnit.kilo)
    assert result == 1_000_000_000.0

def test_convert_si_prefix_si_unit_small_to_large():
    """Test convert_si_prefix with a smaller prefix to a larger prefix (milli to mega)."""
    # SIUnit.mega.value = 6, SIUnit.milli.value = -3. Difference = 6 - (-3) = 9. 10^9
    # Expected: 1 * 10^(6 - (-3)) = 10^9
    result = convert_si_prefix(1, SIUnit.milli, SIUnit.mega)
    assert result == 1_000_000_000.0

def test_convert_binary_prefix_binary_unit_giga_to_mega():
    """Test convert_binary_prefix when known_prefix and unknown_prefix are BinaryUnit enums (giga to mega)."""
    # Expected: 1024 (from doctest/known values)
    result = convert_binary_prefix(1, BinaryUnit.giga, BinaryUnit.mega)
    assert result == 1024.0

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import SIUnit, BinaryUnit, convert_si_prefix, convert_binary_prefix

def test_convert_si_prefix_branch_handling_string_input():
    """
    FIX: Ensure the logic correctly handles string inputs for both known_prefix and unknown_prefix,
    specifically testing the path where both are strings, which is covered by doctests but good to isolate.
    This covers the logic flow where string inputs are converted to SIUnit Enum members before calculation.
    """
    # Test case derived from doctest: convert_si_prefix(1, 'giga', 'mega') == 1000
    result = convert_si_prefix(1, 'giga', 'mega')
    assert result == 1000.0

def test_convert_si_prefix_branch_handling_mixed_case_string_input():
    """
    FIX: Ensure the logic correctly handles mixed-case string inputs for SI units,
    which should be normalized to lowercase before lookup.
    This covers the path where string inputs are provided.
    """
    # Test case derived from doctest: convert_si_prefix(1, 'gIGa', 'mEGa') == 1000
    result = convert_si_prefix(1, 'gIGa', 'mEGa')
    assert result == 1000.0

def test_convert_si_prefix_branch_handling_si_unit_to_si_unit():
    """
    FIX: Test the case where both inputs are SIUnit enums, ensuring the power calculation is correct.
    This covers the path where both inputs are SIUnit enums.
    Test case derived from doctest: convert_si_prefix(1, SIUnit.giga, SIUnit.mega) == 1000
    """
    result = convert_si_prefix(1, SIUnit.giga, SIUnit.mega)
    assert result == 1000.0

def test_convert_si_prefix_branch_handling_si_unit_to_si_unit_inverse():
    """
    FIX: Test the inverse SI unit conversion path, ensuring the exponent calculation yields the correct reciprocal.
    Test case derived from doctest: convert_si_prefix(1, SIUnit.mega, SIUnit.giga) == 0.001
    """
    result = convert_si_prefix(1, SIUnit.mega, SIUnit.giga)
    assert result == 0.001

def test_convert_si_prefix_branch_handling_si_unit_to_si_unit_identity():
    """
    FIX: Test the identity case where both prefixes are the same SIUnit, ensuring the result is 1.
    Test case derived from doctest: convert_si_prefix(1, SIUnit.kilo, SIUnit.kilo) == 1
    """
    result = convert_si_prefix(1, SIUnit.kilo, SIUnit.kilo)
    assert result == 1.0

def test_convert_binary_prefix_branch_handling_binary_unit_to_binary_unit():
    """
    FIX: Test the case where both inputs are BinaryUnit enums, ensuring the power calculation is correct.
    This covers the path where both inputs are BinaryUnit enums.
    Test case derived from doctest: convert_binary_prefix(1, BinaryUnit.giga, BinaryUnit.mega) == 1024
    """
    result = convert_binary_prefix(1, BinaryUnit.giga, BinaryUnit.mega)
    assert result == 1024.0

def test_convert_binary_prefix_branch_handling_binary_unit_to_binary_unit_inverse():
    """
    FIX: Test the inverse Binary prefix conversion path, ensuring the exponent calculation yields the correct reciprocal.
    Test case derived from doctest: convert_binary_prefix(1, BinaryUnit.mega, BinaryUnit.giga) == 0.0009765625
    """
    result = convert_binary_prefix(1, BinaryUnit.mega, BinaryUnit.giga)
    assert result == 0.0009765625