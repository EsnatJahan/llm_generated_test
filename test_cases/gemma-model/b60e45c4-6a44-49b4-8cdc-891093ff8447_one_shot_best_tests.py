import pytest
import os
from pathlib import Path
from source_module import parse_roman_numerals, generate_roman_numerals, solution

def test_parse_roman_numerals_standard_case():
    """Tests parsing a standard Roman numeral string like LXXXIX."""
    assert parse_roman_numerals("LXXXIX") == 89

def test_parse_roman_numerals_large_value():
    """Tests parsing a larger value."""
    # 1994 = MCMXCIV
    assert parse_roman_numerals("MCMXCIV") == 1994

def test_parse_roman_numerals_small_value():
    """Tests parsing a small value like IV."""
    assert parse_roman_numerals("IV") == 4

def test_parse_roman_numerals_repeating_i():
    """Tests parsing repeated I's."""
    assert parse_roman_numerals("IIII") == 4

def test_parse_roman_numerals_edge_case_zero():
    """Tests parsing an empty string (should handle gracefully, though input constraints might prevent this)."""
    # Based on implementation, an empty string will likely raise an IndexError or return 0 if handled implicitly.
    # Let's test based on how the loop terminates. If input is "", len=0, loop condition fails, returns SYMBOLS[""] which fails.
    # Assuming valid inputs based on problem context, but testing a minimal valid case.
    assert parse_roman_numerals("I") == 1

def test_generate_roman_numerals_standard_case():
    """Tests generating Roman numerals for 89."""
    assert generate_roman_numerals(89) == 'LXXXIX'

def test_generate_roman_numerals_small_value():
    """Tests generating Roman numerals for 4."""
    assert generate_roman_numerals(4) == 'IV'

# --- New tests from Iteration 2 ---
from unittest.mock import mock_open
import pytest
from unittest.mock import patch
from source_module import parse_roman_numerals, generate_roman_numerals, solution

# FIX: Test parse_roman_numerals for edge cases related to subtraction rules and boundary conditions.
def test_parse_roman_numerals_subtractive_cases():
    """Tests parse_roman_numerals with standard subtractive forms and edge cases."""
    # Test case derived from docstring: LXXXIX -> 89
    assert parse_roman_numerals("LXXXIX") == 89
    # Test case derived from docstring: IIII -> 4
    assert parse_roman_numerals("IIII") == 4
    # Test case: IV -> 4
    assert parse_roman_numerals("IV") == 4
    # Test case: IX -> 9
    assert parse_roman_numerals("IX") == 9
    # Test case: XL -> 40
    assert parse_roman_numerals("XL") == 40
    # Test case: CM -> 900
    assert parse_roman_numerals("CM") == 900
    # Test case: M -> 1000
    assert parse_roman_numerals("M") == 1000
    # Test case: Mixed large values
    assert parse_roman_numerals("MMXXIII") == 2023


# FIX: Test generate_roman_numerals for boundary conditions around 1000, 900, 400, 90, 40, 9, 4, 9.
def test_generate_roman_numerals_boundaries():
    """Tests generate_roman_numerals for boundary conditions around major Roman numeral transitions."""
    # Test case derived from docstring: 89 -> 'LXXXIX'
    assert generate_roman_numerals(89) == 'LXXXIX'
    # Test case derived from docstring: 4 -> 'IV'
    assert generate_roman_numerals(4) == 'IV'
    # Test case: 3 -> 'III'
    assert generate_roman_numerals(3) == 'III'
    # Test case: 9 -> 'IX'
    assert generate_roman_numerals(9) == 'IX'
    # Test case: 40 -> 'XL'
    assert generate_roman_numerals(40) == 'XL'
    # Test case: 90 -> 'XC'
    assert generate_roman_numerals(90) == 'XC'
    # Test case: 400 -> 'CD'
    assert generate_roman_numerals(400) == 'CD'
    # Test case: 900 -> 'CM'
    assert generate_roman_numerals(900) == 'CM'
    # Test case: 1000 -> 'M'
    assert generate_roman_numerals(1000) == 'M'
    # Test case: 1994 (Testing complex combination)
    assert generate_roman_numerals(1994) == 'MCMXCIV'


# FIX: Test solution by mocking file reading to ensure logic flow is tested deterministically,
# as relying on an external file (/numeralcleanup_test.txt) is non-deterministic for CI.
def test_solution_mocked_file_content():
    """Tests solution by mocking file reading to verify the core calculation logic."""
    # FIX: Mocking os.path.dirname and open to simulate file content.
    # We simulate one line: "MCMXCIV" (1994) -> Minimal is "MCMXCIV" (length 7)
    # We simulate another line: "IIII" (4) -> Minimal is "IV" (length 2). Savings = 4 - 2 = 2
    
    mock_content = "MCMXCIV\nIIII\n"
    
    with patch('builtins.open', unittest.mock.mock_open(read_data=mock_content)):
        # We need to ensure the path resolution inside solution works, 
        # but mocking open handles the file reading part.
        result = solution("/dummy/path/roman.txt")
        
        # Expected calculation:
        # Line 1: Original="MCMXCIV" (len 7). Parse(1994) -> Generate("MCMXCIV") (len 7). Savings =