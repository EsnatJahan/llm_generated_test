from __future__ import annotations
import pytest
from source_module import allocation_num

def test_allocation_num_normal_case_1():
    """Test allocation_num with inputs matching the first doctest example."""
    number_of_bytes = 16647
    partitions = 4
    expected = ['1-4161', '4162-8322', '8323-12483', '12484-16647']
    assert allocation_num(number_of_bytes, partitions) == expected

def test_allocation_num_normal_case_2():
    """Test allocation_num with inputs matching the second doctest example."""
    number_of_bytes = 50000
    partitions = 5
    expected = ['1-10000', '10001-20000', '20001-30000', '30001-40000', '40001-50000']
    assert allocation_num(number_of_bytes, partitions) == expected

def test_allocation_num_edge_case_small_partitions():
    """Test allocation_num where partitions is small relative to bytes."""
    number_of_bytes = 100
    partitions = 2
    # 100 // 2 = 50. Partition 1: 1-50. Partition 2: 51-100
    expected = ['1-50', '51-100']
    assert allocation_num(number_of_bytes, partitions) == expected

def test_allocation_num_edge_case_remainder():
    """Test allocation_num where there is a remainder (non-perfect division)."""
    number_of_bytes = 101
    partitions = 3
    # 101 // 3 = 33.
    # i=0: start=1, end=33
    # i=1: start=34, end=66
    # i=2 (last): start=67, end=101
    expected = ['1-33', '34-66', '67-101']
    assert allocation_num(number_of_bytes, partitions) == expected

def test_allocation_num_boundary_case_partitions_equals_bytes():
    """Test allocation_num where partitions equals number_of_bytes."""
    number_of_bytes = 10
    partitions = 10
    # bytes_per_partition = 1. Each partition should be 1-1.
    expected = ['1-1', '2-2', '3-3', '4-4', '5-5', '6-6', '7-7', '8-8', '9-9', '10-10']
    assert allocation_num(number_of_bytes, partitions) == expected

def test_allocation_num_boundary_case_partitions_one():
    """Test allocation_num when partitions is 1."""
    number_of_bytes = 50
    partitions = 1
    expected = ['1-50']
    assert allocation_num(number_of_bytes, partitions) == expected

def test_allocation_num_error_partitions_greater_than_bytes():
    """Test that ValueError is raised when partitions > number_of_bytes."""
    number_of_bytes = 888
    partitions = 999
    with pytest.raises(ValueError) as excinfo:
        allocation_num(number_of_bytes, partitions)
    assert "partitions can not > number_of_bytes!" in str(excinfo.value)

def test_allocation_num_error_partitions_is_zero():
    """Test that ValueError is raised when partitions is zero."""
    number_of_bytes = 100
    partitions = 0
    with pytest.raises(ValueError) as excinfo:
        allocation_num(number_of_bytes, partitions)
    assert "partitions must be a positive number!" in str(excinfo.value)

def test_allocation_num_error_partitions_is_negative():
    """Test that ValueError is raised when partitions is negative."""
    number_of_bytes = 100
    partitions = -4