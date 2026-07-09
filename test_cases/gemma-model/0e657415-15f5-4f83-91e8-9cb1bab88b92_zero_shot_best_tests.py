import pytest
from source_module import aliquot_sum

def test_aliquot_sum_standard_case_15():
    """Tests the aliquot sum for the number 15, expecting 9 based on doctest."""
    assert aliquot_sum(15) == 9

def test_aliquot_sum_standard_case_6():
    """Tests the aliquot sum for the number 6, expecting 6 based on doctest."""
    assert aliquot_sum(6) == 6

def test_aliquot_sum_standard_case_12():
    """Tests the aliquot sum for the number 12, expecting 16 based on doctest."""
    assert aliquot_sum(12) == 16

def test_aliquot_sum_edge_case_one():
    """Tests the aliquot sum for 1, expecting 0 based on doctest."""
    assert aliquot_sum(1) == 0

def test_aliquot_sum_standard_case_19():
    """Tests the aliquot sum for 19 (a prime number), expecting 1 based on doctest."""
    assert aliquot_sum(19) == 1

def test_aliquot_sum_prime_number():
    """Tests the aliquot sum for a prime number (e.g., 7), expecting 1."""
    # Divisors of 7 less than 7: only 1. Sum is 1.
    assert aliquot_sum(7) == 1

def test_aliquot_sum_composite_number_with_many_divisors():
    """Tests a composite number with multiple divisors (e.g., 10). Divisors: 1, 2, 5. Sum: 8."""
    # Divisors of 10 less than 10: 1, 2, 5. Sum = 1 + 2 + 5 = 8
    assert aliquot_sum(10) == 8

def test_aliquot_sum_power_of_two():
    """Tests the aliquot sum for a power of two (e.g., 8). Divisors: 1, 2, 4. Sum: 7."""
    # Divisors of 8 less than 8: 1, 2, 4. Sum = 1 + 2 + 4 = 7
    assert aliquot_sum(8) == 7

def test_aliquot_sum_large_number():
    """Tests a moderately large number (e.g., 20). Divisors: 1, 2, 4, 5, 10. Sum: 22."""
    # Divisors of 20 less than 20: 1, 2, 4, 5, 10. Sum = 22
    assert aliquot_sum(20) == 22

def test_aliquot_sum_negative_input_raises_value_error():
    """Tests that a negative integer input raises a ValueError."""
    with pytest.raises(ValueError, match="Input must be positive"):
        aliquot_sum(-1)

def test_aliquot_sum_zero_input_raises_value_error():
    """Tests that input 0 raises a ValueError."""
    with pytest.raises(ValueError, match="Input must be positive"):
        aliquot_sum(0)

def test_aliquot_sum_float_input_raises_value_error():
    """Tests that a float input raises a ValueError."""
    with pytest.raises(ValueError, match="Input must be an integer"):
        aliquot_sum(1.6)

def test_aliquot_sum_non_integer_input_raises_value_error():
    """Tests that a non-integer input (like a float) raises a ValueError."""
    with pytest.raises(ValueError, match="Input must be an integer"):
        aliquot_sum(5.5)