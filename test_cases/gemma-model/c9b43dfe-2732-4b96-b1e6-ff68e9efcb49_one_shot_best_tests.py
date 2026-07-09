import pytest
from source_module import sum_digit_factorials, chain_length, solution

def test_sum_digit_factorials_known_values():
    """Test sum_digit_factorials against known values from documentation."""
    assert sum_digit_factorials(145) == 145
    assert sum_digit_factorials(45361) == 871
    assert sum_digit_factorials(540) == 145

def test_sum_digit_factorials_basic_cases():
    """Test sum_digit_factorials for simple inputs."""
    # 1! + 4! + 5! = 1 + 24 + 120 = 145
    assert sum_digit_factorials(145) == 145
    # 540: 5! + 4! + 0! = 120 + 24 + 1 = 145
    assert sum_digit_factorials(540) == 145
    # Test a number with multiple digits, e.g., 12
    # 1! + 2! = 1 + 2 = 3
    assert sum_digit_factorials(12) == 3
    # Test a number with 0s, e.g., 10
    # 1! + 0! = 1 + 1 = 2
    assert sum_digit_factorials(10) == 2

def test_sum_digit_factorials_edge_cases():
    """Test sum_digit_factorials for edge cases like 0 and 1."""
    # 0: 0! = 1
    assert sum_digit_factorials(0) == 1
    # 1: 1! = 1
    assert sum_digit_factorials(1) == 1
    # Single digit number 6: 6! = 720
    assert sum_digit_factorials(6) == 720

def test_chain_length_known_values():
    """Test chain_length against known values from documentation."""
    # chain_length(10101) -> 11
    assert chain_length(10101) == 11
    # chain_length(555) -> 20
    assert chain_length(555) == 20
    # chain_length(178924) -> 39
    assert chain_length(178924) == 39

def test_chain_length_cycle_detection():
    """Test chain_length when a cycle is detected (next_number is in previous set)."""
    # Test a known cycle member: 169 -> 36301 -> 1454 -> 169 (length 3)
    # Starting at 169, the next number is 36301.
    # If we start at 36301, the next is 1454.
    # If we start at 1454, the next is 169, which is in the previous set {36301, 1454}.
    # chain_length(1454, previous={36301}) should return 0 if 169 is the next.
    # Let's trace: chain_length(1454, previous={36301})
    # next_number = sum_digit_factorials(1454) = 1! + 4! + 5! + 4! = 1 + 24 + 120 + 24 = 169.
    # 169 is not in {36301}. previous becomes {36301, 1454}.
    # Recurse: chain_length(169, previous={36301, 1454})
    # 169 is not in {36301, 1454}. previous becomes {36301, 1454, 169}.
    # Recurse: chain_length(36301, previous={36301, 1454, 169})
    # next_number = sum_digit_factorials(3