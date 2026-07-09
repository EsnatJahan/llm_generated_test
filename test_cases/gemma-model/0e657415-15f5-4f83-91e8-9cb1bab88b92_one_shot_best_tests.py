import pytest
from source_module import aliquot_sum

def test_aliquot_sum_standard_case_15():
    """Tests the aliquot sum for the number 15, expecting 9 (1 + 3 + 5)."""
    assert aliquot_sum(15) == 9

def test_aliquot_sum_standard_case_6():
    """Tests the aliquot sum for the number 6, expecting 6 (1 + 2 + 3)."""
    assert aliquot_sum(6) == 6

def test_aliquot_sum_standard_case_12():
    """Tests the aliquot sum for the number 12, expecting 16 (1 + 2 + 3 + 4 + 6)."""
    assert aliquot_sum(12) == 16

def test_aliquot_sum_edge_case_one():
    """Tests the aliquot sum for 1, expecting 0."""
    assert aliquot_sum(1) == 0

def test_aliquot_sum_prime_number_19():
    """Tests the aliquot sum for a prime number 19, expecting 1 (only 1 divides 19)."""
    assert aliquot_sum(19) == 1

def test_aliquot_sum_non_prime_composite_20():
    """Tests the aliquot sum for 20 (divisors: 1, 2, 4, 5, 10; sum = 22)."""
    # Divisors of 20 less than 20: 1, 2, 4, 5, 10. Sum = 22.
    assert aliquot_sum(20) == 22

def test_aliquot_sum_large_number():
    """Tests a slightly larger composite number."""
    # Divisors of 24: 1, 2, 3, 4, 6, 8, 12. Sum = 36.
    assert aliquot_sum(24) == 36

def test_aliquot_sum_input_zero_raises_value_error():
    """Tests that calling aliquot_sum with 0 raises a ValueError."""
    with pytest.raises(ValueError, match="Input must be positive"):
        aliquot_sum(0)

def test_aliquot_sum_input_negative_raises_value_error():
    """Tests that calling aliquot_sum with a negative number raises a ValueError."""
    with pytest.raises(ValueError, match="Input must be positive"):
        aliquot_sum(-1)

def test_aliquot_sum_input_float_raises_value_error():
    """Tests that calling aliquot_sum with a float raises a ValueError."""
    with pytest.raises(ValueError, match="Input must be an integer"):
        aliquot_sum(1.6)

def test_aliquot_sum_input_non_integer_raises_value_error():
    """Tests that calling aliquot_sum with a non-integer type (like a string) raises a ValueError."""
    with pytest.raises(ValueError, match="Input must be an integer"):
        aliquot_sum("abc")