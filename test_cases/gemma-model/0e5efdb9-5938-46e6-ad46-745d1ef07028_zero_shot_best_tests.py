import pytest
from source_module import xor_gate

def test_xor_gate_zero_zero():
    """Test case for xor_gate with both inputs being 0."""
    assert xor_gate(0, 0) == 0

def test_xor_gate_zero_one():
    """Test case for xor_gate with input 1 being 0 and input 2 being 1."""
    assert xor_gate(0, 1) == 1

def test_xor_gate_one_zero():
    """Test case for xor_gate with input 1 being 1 and input 2 being 0."""
    assert xor_gate(1, 0) == 1

def test_xor_gate_one_one():
    """Test case for xor_gate with both inputs being 1."""
    assert xor_gate(1, 1) == 0

def test_xor_gate_zero_zero_multiple_zeros():
    """Test case for xor_gate with multiple zeros (even count of zeros is even)."""
    # (0, 0) -> count(0) = 2. 2 % 2 = 0
    assert xor_gate(0, 0) == 0

def test_xor_gate_one_one_multiple_ones():
    """Test case for xor_gate with multiple ones (even count of ones is even)."""
    # (1, 1) -> count(0) = 0. 0 % 2 = 0
    assert xor_gate(1, 1) == 0

def test_xor_gate_zero_one_multiple_zeros():
    """Test case for xor_gate with one one and multiple zeros."""
    # (0, 0) -> count(0) = 2. 2 % 2 = 0 (Wait, the implementation counts 0s)
    # Implementation: (input_1, input_2).count(0) % 2
    # For (0, 0): count(0) = 2. 2 % 2 = 0. (Matches test_xor_gate_zero_zero)
    # For (0, 1): count(0) = 1. 1 % 2 = 1.
    assert xor_gate(0, 1) == 1

def test_xor_gate_one_zero_multiple_zeros():
    """Test case for xor_gate with one one and multiple zeros."""
    # For (1, 0): count(0) = 1. 1 % 2 = 1.
    assert xor_gate(1, 0) == 1

def test_xor_gate_mixed_inputs():
    """Test case for mixed inputs (0, 1) and (1, 0) to ensure logic holds."""
    assert xor_gate(0, 1) == 1
    assert xor_gate(1, 0) == 1