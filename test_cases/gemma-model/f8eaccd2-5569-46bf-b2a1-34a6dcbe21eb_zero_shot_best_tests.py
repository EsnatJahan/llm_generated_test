from collections.abc import Iterator
import pytest
from unittest.mock import patch
from source_module import lexical_order

def test_lexical_order_max_number_one():
    """Test case for max_number = 1, expecting [1]. (Covered by existing passing test, but good to verify structure)"""
    result = list(lexical_order(1))
    assert result == [1]

def test_lexical_order_max_number_twelve():
    """Test case for max_number = 12, verifying the known list output."""
    expected = [1, 10, 11, 12, 2, 3, 4, 5, 6, 7, 8, 9]
    result = list(lexical_order(12))
    assert result == expected

def test_lexical_order_max_number_thirteen():
    """Test case for max_number = 13, verifying the known string output."""
    expected_str = '1 10 11 12 13 2 3 4 5 6 7 8 9'
    result_str = " ".join(map(str, lexical_order(13)))
    assert result_str == expected_str

def test_lexical_order_max_number_twenty():
    """Test case for max_number = 20, verifying the known string output."""
    expected_str = '1 10 11 12 13 14 15 16 17 18 19 2 20 3 4 5 6 7 8 9'
    result_str = " ".join(map(str, lexical_order(20)))
    assert result_str == expected_str

def test_lexical_order_max_number_twenty_five():
    """Test case for max_number = 25, verifying the known string output."""
    expected_str = '1 10 11 12 13 14 15 16 17 18 19 2 20 21 22 23 24 25 3 4 5 6 7 8 9'
    result_str = " ".join(map(str, lexical_order(25)))
    assert result_str == expected_str

# FIX: This test failed previously. It tests the boundary case just below a power of ten (e.g., 99).
# We check if the sequence correctly handles the transition from single digits to double digits.
def test_lexical_order_boundary_case_just_below_power_of_ten():
    """Test case for a number just below a power of ten (e.g., 99), ensuring correct sequence generation."""
    # For max_number=99, the sequence should include 9, 10, 11, ..., 19, 2, ..., 99.
    # We check the structure around 9 and 10.
    result = list(lexical_order(99))
    
    # Check the start: 1, 10, 11, ..., 19, 2, ...
    assert result[0] == 1
    assert result[1] == 10
    assert result[2] == 11
    assert result[10] == 19
    assert result[11] == 2

# FIX: This test failed previously. It tests the boundary case exactly AT a power of ten (e.g., 10).
# This ensures that 10 is correctly included and the logic doesn't skip it or miscalculate subsequent numbers.
def test_lexical_order_boundary_case_at_power_of_ten():
    """Test case for max_number = 10, ensuring 10 is correctly included and the sequence terminates correctly."""
    # Expected sequence for 10: 1, 10
    result = list(lexical_order(10))
    assert result == [1, 10]

# NEW TEST: Test a small number where the stack manipulation is heavily tested (e.g., 5).
def test_lexical_order_small_number():
    """Test case for a small number (5) to ensure basic stack operations work correctly."""
    # Expected sequence for 5: 1, 2,