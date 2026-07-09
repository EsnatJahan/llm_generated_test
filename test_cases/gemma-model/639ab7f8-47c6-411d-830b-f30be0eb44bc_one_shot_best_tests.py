import pytest
from source_module import partition

def test_partition_known_values():
    """Test partition function against known values from documentation."""
    assert partition(5) == 7
    assert partition(7) == 15
    assert partition(100) == 190569292
    assert partition(1000) == 24061467864032622473692149727991

def test_partition_zero_input():
    """Test partition function with input 0, expecting IndexError based on doctest."""
    # The doctest suggests partition(0) raises IndexError.
    with pytest.raises(IndexError):
        partition(0)

def test_partition_negative_input():
    """Test partition function with negative input, expecting IndexError based on doctest."""
    # The doctest suggests partition(-7) raises IndexError.
    with pytest.raises(IndexError):
        partition(-7)

def test_partition_float_input():
    """Test partition function with float input, expecting TypeError based on doctest."""
    # The doctest suggests partition(7.8) raises TypeError.
    with pytest.raises(TypeError):
        partition(7.8)

def test_partition_small_positive_integer():
    """Test partition function for a small positive integer (e.g., 1)."""
    # Based on the logic, partition(1) should be calculated.
    # The memoization table size is (m+1) x (m+1). For m=1, size is 2x2.
    # memo[1][0] = 1.
    # n=1: k=1: memo[1][1] += memo[1][0] (1) + (1-1 > 0 is False) => memo[1][1] = 1.
    # Returns memo[1][1-1] = memo[1][0] = 1.
    assert partition(1) == 1

def test_partition_two():
    """Test partition function for input 2."""
    # Partition(2) should be 2 (2, 1+1).
    # Based on the logic, partition(2) should be 2.
    assert partition(2) == 2

def test_partition_three():
    """Test partition function for input 3."""
    # Partition(3) should be 3 (3, 2+1, 1+1+1).
    # Based on the logic, partition(3) should be 3.
    assert partition(3) == 3

def test_partition_four():
    """Test partition function for input 4."""
    # Partition(4) should be 5 (4, 3+1, 2+2, 2+1+1, 1+1+1+1).
    # Based on the logic, partition(4) should be 5.
    assert partition(4) == 5