import pytest
from source_module import is_strobogrammatic, is_strobogrammatic2

def test_is_strobogrammatic_valid_cases():
    """Test is_strobogrammatic with known strobogrammatic numbers."""
    assert is_strobogrammatic("69") is True
    assert is_strobogrammatic("88") is True
    assert is_strobogrammatic("818") is True
    assert is_strobogrammatic("609") is True
    assert is_strobogrammatic("96") is True
    assert is_strobogrammatic("101") is True
    assert is_strobogrammatic("0") is True
    assert is_strobogrammatic("1") is True

def test_is_strobogrammatic_invalid_cases():
    """Test is_strobogrammatic with non-strobogrammatic numbers."""
    assert is_strobogrammatic("123") is False
    assert is_strobogrammatic("61") is False
    assert is_strobogrammatic("888") is False
    assert is_strobogrammatic("606") is False
    assert is_strobogrammatic("99") is False
    assert is_strobogrammatic("68") is False

def test_is_strobogrammatic_edge_cases():
    """Test is_strobogrammatic with edge cases like empty string or single digits."""
    # Based on the logic, an empty string might behave unexpectedly, but let's test based on implementation.
    # len("") is 0, i=0, j=-1. Loop condition i <= j (0 <= -1) is False. Returns True.
    assert is_strobogrammatic("") is True 
    assert is_strobogrammatic("00") is True
    assert is_strobogrammatic("609") is True # Already covered, but good for boundary check

def test_is_strobogrammatic2_valid_cases():
    """Test is_strobogrammatic2 with known strobogrammatic numbers."""
    assert is_strobogrammatic2("69") is True
    assert is_strobogrammatic2("88") is True
    assert is_strobogrammatic2("818") is True
    assert is_strobogrammatic2("609") is True
    assert is_strobogrammatic2("96") is True
    assert is_strobogrammatic2("0") is True
    assert is_strobogrammatic2("101") is True

def test_is_strobogrammatic2_invalid_cases():
    """Test is_strobogrammatic2 with non-strobogrammatic numbers."""
    assert is_strobogrammatic2("123") is False
    assert is_strobogrammatic2("61") is False
    assert is_strobogrammatic2("888") is False
    assert is_strobogrammatic2("606") is False
    assert is_strobogrammatic2("99") is False
    assert is_strobogrammatic2("68") is False

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import is_strobogrammatic, is_strobogrammatic2

def test_is_strobogrammatic_basic_valid_cases():
    """Test is_strobogrammatic with known valid strobogrammatic numbers."""
    # FIX: Ensure basic valid cases are covered, especially those involving 6/9 pairs.
    assert is_strobogrammatic("69") is True
    assert is_strobogrammatic("88") is True
    assert is_strobogrammatic("818") is True
    assert is_strobogrammatic("609") is True  # 6 -> 9, 0 -> 0, 9 -> 6

def test_is_strobogrammatic_basic_invalid_cases():
    """Test is_strobogrammatic with known invalid numbers."""
    # FIX: Test cases that should immediately fail based on digit pairs.
    assert is_strobogrammatic("123") is False
    assert is_strobogrammatic("61") is False  # 6 must pair with 9 or 6
    assert is_strobogrammatic("888") is False # Odd length, middle digit must be self-symmetric (0, 1, 8)
    assert is_strobogrammatic("601") is False # 6 must pair with 9 or 6

def test_is_strobogrammatic_edge_case_zero():
    """Test is_strobogrammatic with zero, which is self-symmetric."""
    # FIX: Test the boundary case involving '0'.
    assert is_strobogrammatic("0") is True
    assert is_strobogrammatic("609") is True # Already covered, but good to re-verify structure

def test_is_strobogrammatic_edge_case_single_digit():
    """Test is_strobogrammatic with single digits (0, 1, 8 are valid)."""
    # FIX: Test single digits explicitly.
    assert is_strobogrammatic("0") is True
    assert is_strobogrammatic("1") is True
    assert is_strobogrammatic("8") is True
    assert is_strobogrammatic("2") is False

def test_is_strobogrammatic_edge_case_complex_valid():
    """Test a longer, complex valid number."""
    # FIX: Test a longer valid number to ensure loop logic handles multiple pairs correctly.
    assert is_strobogrammatic("6986") is True # 69 -> 69, 86 -> 89 (Wait, 6986 reversed is 9689. 69 -> 69, 86 -> 89. This is wrong. 6986 reversed is 9689. 6->9, 9->6, 8->8, 6->9. So 6986 is NOT strobogrammatic.)
    # Let's re-evaluate 6986:
    # i=0, j=3: num[0]+num[3] = "66". In comb? No. Should be False.
    assert is_strobogrammatic("6986") is False

    assert is_strobogrammatic("81818") is True # 81818 reversed is 81818

def test_is_strobogrammatic2_valid_cases():
    """Test is_strobogrammatic2 with known valid inputs."""
    # FIX: Ensure is_strobogrammatic2 handles standard valid cases.
    assert is_strobogrammatic2("69") is True
    assert is_strobogrammatic2("88") is True
    assert is_strobogrammatic2("818") is True
    assert is_strobogrammatic2("609") is True

def test_is_strobogrammatic2_invalid_cases():
    """Test is_strobogrammatic2 with known invalid inputs."""
    # FIX: Ensure is_strobogrammatic2 correctly identifies invalid cases.
    assert is_strobogrammatic2("123") is False
    assert is_strobogrammatic2("61") is False
    assert is_strobogrammatic2("68") is False # 6 maps to 9, 8 maps to 8. 68 reversed is 89