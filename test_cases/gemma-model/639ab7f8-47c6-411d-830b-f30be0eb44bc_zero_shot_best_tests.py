import pytest
from source_module import partition

def test_partition_small_positive_number():
    """Tests the partition function for a small positive integer (n=5)."""
    # Based on doctest: partition(5) == 7
    assert partition(5) == 7

def test_partition_small_positive_number_seven():
    """Tests the partition function for n=7."""
    # Based on doctest: partition(7) == 15
    assert partition(7) == 15

def test_partition_zero():
    """Tests the partition function for n=0, expecting an IndexError based on doctest."""
    # Doctest expects IndexError for partition(0)
    with pytest.raises(IndexError):
        partition(0)

def test_partition_negative_number():
    """Tests the partition function for a negative input, expecting an IndexError based on doctest."""
    # Doctest expects IndexError for partition(-7)
    with pytest.raises(IndexError):
        partition(-7)

def test_partition_large_number_100():
    """Tests the partition function for n=100."""
    # Based on doctest: partition(100) == 190569292
    expected_value = 190569292
    assert partition(100) == expected_value

def test_partition_large_number_1000():
    """Tests the partition function for n=1000."""
    # Based on doctest: partition(1_000) == 24061467864032622473692149727991
    expected_value = 24061467864032622473692149727991
    assert partition(1000) == expected_value

def test_partition_boundary_case_one():
    """Tests the partition function for the smallest positive integer, n=1."""
    # Manual check: partition(1) should be 1 (partition is just {1})
    # The implementation seems complex, but for n=1, the result should be 1.
    assert partition(1) == 1

def test_partition_boundary_case_two():
    """Tests the partition function for n=2."""
    # Manual check: partition(2) should be 2 ({2}, {1, 1})
    assert partition(2) == 2

def test_partition_boundary_case_three():
    """Tests the partition function for n=3."""
    # Manual check: partition(3) should be 3 ({3}, {2, 1}, {1, 1, 1})
    assert partition(3) == 3

def test_partition_float_input():
    """Tests the partition function with a float input, expecting a TypeError based on doctest."""
    # Doctest expects TypeError for partition(7.8)
    with pytest.raises(TypeError):
        partition(7.8)