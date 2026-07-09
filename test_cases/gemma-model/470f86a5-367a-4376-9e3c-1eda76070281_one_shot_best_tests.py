import pytest
from source_module import ugly_numbers

def test_ugly_numbers_zero_index():
    """Tests the case where n is 0, expecting the first ugly number (1)."""
    assert ugly_numbers(0) == 1

def test_ugly_numbers_negative_n():
    """Tests the case where n is negative, expecting the first ugly number (1) based on doctest."""
    assert ugly_numbers(-5) == 1

def test_ugly_numbers_small_n():
    """Tests a small positive integer n (n=1, 2, 3) to check initial sequence generation."""
    # Sequence starts: 1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15...
    assert ugly_numbers(1) == 1
    assert ugly_numbers(2) == 2
    assert ugly_numbers(3) == 3
    assert ugly_numbers(4) == 4
    assert ugly_numbers(5) == 5

def test_ugly_numbers_known_value_20():
    """Tests against the known correct value for n=20."""
    assert ugly_numbers(20) == 36

def test_ugly_numbers_known_value_100():
    """Tests against the known correct value for n=100."""
    assert ugly_numbers(100) == 1536

def test_ugly_numbers_boundary_case_n_one():
    """Tests the boundary case n=1."""
    assert ugly_numbers(1) == 1

def test_ugly_numbers_large_n():
    """Tests a moderately large number to ensure the logic scales correctly."""
    # Based on the sequence, the 10th ugly number is 12.
    assert ugly_numbers(10) == 12

def test_ugly_numbers_sequence_progression():
    """Tests a sequence where the next ugly number is determined by 2, 3, or 5."""
    # Ugly numbers: 1, 2, 3, 4(2*2), 5, 6(2*3), 8(2*4 or 2*2*2), 9(3*3), 10(2*5), 12(2*6 or 3*4), 15(3*5)
    # n=11 should be 15
    assert ugly_numbers(11) == 15
    # n=12 should be 16 (min(2*8=16, 3*5=15, 5*3=15) -> wait, 15 is min. Let's retrace)
    # Ugly nums up to 15: [1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15]
    # next_2 = 12*2 = 24
    # next_3 = 9*3 = 27
    # next_5 = 3*5 = 15
    # next_num = 15. i5 increments.
    # n=12 should be 16 (min(2*8=16, 3*5=15, 5*3=15) -> 15 is min)
    # Let's check the code logic for n=12:
    # Loop runs for _ in range(1, 12) -> 11 iterations.
    # After 11 iterations, ugly_nums has 12 elements (index 0 to 11). We return ugly_nums[-1].
    # We need to verify the 12th element.
    # The 12th ugly number is 16.
    assert ugly_numbers(12) == 16