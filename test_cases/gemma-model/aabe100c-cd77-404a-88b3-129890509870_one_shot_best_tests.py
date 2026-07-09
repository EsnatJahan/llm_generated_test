from __future__ import annotations
import pytest
from source_module import allocation_num

def test_allocation_num_normal_case_1():
    """Test allocation_num with known correct values for 16647 bytes and 4 partitions."""
    expected = ['1-4161', '4162-8322', '8323-12483', '12484-16647']
    assert allocation_num(16647, 4) == expected

def test_allocation_num_normal_case_2():
    """Test allocation_num with known correct values for 50000 bytes and 5 partitions."""
    expected = ['1-10000', '10001-20000', '20001-30000', '30001-40000', '40001-50000']
    assert allocation_num(50000, 5) == expected

def test_allocation_num_edge_case_small_partitions():
    """Test allocation_num where partitions is small relative to bytes."""
    # 10 bytes, 2 partitions. 10 // 2 = 5.
    # P1: 1-5, P2: 6-10
    assert allocation_num(10, 2) == ['1-5', '6-10']

def test_allocation_num_edge_case_large_partitions_exact_division():
    """Test allocation_num where number_of_bytes is perfectly divisible by partitions."""
    # 100 bytes, 10 partitions. 100 // 10 = 10.
    # Each partition should be 10 bytes.
    expected = [f"{i*10 + 1}-{i*10 + 10}" for i in range(10)]
    assert allocation_num(100, 10) == expected

def test_allocation_num_edge_case_large_partitions_remainder():
    """Test allocation_num where there is a remainder (non-exact division)."""
    # 101 bytes, 3 partitions. 101 // 3 = 33.
    # P1: 1-33, P2: 34-66, P3: 67-101
    expected = ['1-33', '34-66', '67-101']
    assert allocation_num(101, 3) == expected

def test_allocation_num_boundary_condition_partitions_equals_bytes():
    """Test boundary condition where partitions equals number_of_bytes."""
    # 10 bytes, 10 partitions. 10 // 10 = 1.
    # Each partition should be 1 byte.
    expected = [f"{i*1 + 1}-{i*1 + 1}" for i in range(10)]
    assert allocation_num(10, 10) == expected

def test_allocation_num_error_case_partitions_greater_than_bytes():
    """Test ValueError when partitions > number_of_bytes (as per doctest)."""
    with pytest.raises(ValueError, match="partitions can not > number_of_bytes!"):
        allocation_num(888, 999)

def test_allocation_num_error_case_partitions_is_zero():
    """Test ValueError when partitions is zero (as per doctest)."""
    with pytest.raises(ValueError, match="partitions must be a positive number!"):
        allocation_num(100, 0)

def test_allocation_num_error_case_partitions_is_negative():
    """Test ValueError when partitions is negative (as per doctest)."""
    with pytest.raises(ValueError, match="partitions must be a positive number!"):
        allocation_num(888, -4)