import pytest
from source_module import xnor_gate


def test_xnor_gate_both_inputs_zero():
    """Test xnor_gate when both inputs are 0, expecting 1 based on doctest."""
    assert xnor_gate(0, 0) == 1

def test_xnor_gate_zero_and_one():
    """Test xnor_gate when inputs are 0 and 1, expecting 0 based on doctest."""
    assert xnor_gate(0, 1) == 0

def test_xnor_gate_one_and_zero():
    """Test xnor_gate when inputs are 1 and 0, expecting 0 based on doctest."""
    assert xnor_gate(1, 0) == 0

def test_xnor_gate_both_inputs_one():
    """Test xnor_gate when both inputs are 1, expecting 1 based on doctest."""
    assert xnor_gate(1, 1) == 1

def test_xnor_gate_negative_inputs():
    """Test xnor_gate with negative integer inputs, expecting 1 if inputs are equal."""
    # Test case: -1 and -1 (equal) -> 1
    assert xnor_gate(-1, -1) == 1
    # Test case: -1 and 0 (different) -> 0
    assert xnor_gate(-1, 0) == 0
    # Test case: 5 and 5 (equal) -> 1
    assert xnor_gate(5, 5) == 1
    # Test case: 5 and 6 (different) -> 0
    assert xnor_gate(5, 6) == 0

def test_xnor_gate_large_numbers():
    """Test xnor_gate with larger positive integers."""
    # Test case: 100 and 100 (equal) -> 1
    assert xnor_gate(100, 100) == 1
    # Test case: 100 and 101 (different) -> 0
    assert xnor_gate(100, 101) == 0