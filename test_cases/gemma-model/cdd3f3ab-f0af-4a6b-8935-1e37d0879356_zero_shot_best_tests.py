import pytest
from source_module import add_bitwise_operator

def test_add_bitwise_operator_positive_integers():
    """Test adding two small positive integers."""
    assert add_bitwise_operator(2, 3) == 5

def test_add_bitwise_operator_larger_numbers():
    """Test adding larger positive integers."""
    # 10 + 20 = 30
    assert add_bitwise_operator(10, 20) == 30

def test_add_bitwise_operator_unequal_magnitudes():
    """Test adding numbers with significantly different magnitudes."""
    # 1 + 100 = 101
    assert add_bitwise_operator(1, 100) == 101

def test_add_bitwise_operator_zero_plus_number():
    """Test adding zero to a positive number."""
    # 0 + 5 = 5
    assert add_bitwise_operator(0, 5) == 5

def test_add_bitwise_operator_number_plus_zero():
    """Test adding a positive number to zero."""
    # 7 + 0 = 7
    assert add_bitwise_operator(7, 0) == 7

def test_add_bitwise_operator_same_numbers():
    """Test adding two identical positive integers."""
    # 4 + 4 = 8
    assert add_bitwise_operator(4, 4) == 8

def test_add_bitwise_operator_edge_case_one():
    """Test addition involving the number one."""
    # 1 + 8 = 9
    assert add_bitwise_operator(1, 8) == 9

def test_add_bitwise_operator_boundary_case_max_int_behavior():
    """Test addition with boundary conditions (using standard integer sizes)."""
    # Test with numbers that might cause carry propagation across many bits
    # 15 + 15 = 30
    assert add_bitwise_operator(15, 15) == 30

def test_add_bitwise_operator_large_numbers():
    """Test addition with larger numbers to ensure bitwise logic holds."""
    # 100 + 255 = 355
    assert add_bitwise_operator(100, 255) == 355

def test_add_bitwise_operator_zero_plus_zero():
    """Test adding zero to zero."""
    # 0 + 0 = 0
    assert add_bitwise_operator(0, 0) == 0