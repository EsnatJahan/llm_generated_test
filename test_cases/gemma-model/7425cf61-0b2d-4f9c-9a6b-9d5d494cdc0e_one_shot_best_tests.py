import pytest
from source_module import or_gate


def test_or_gate_zero_and_zero():
    """Test the OR gate when both inputs are 0."""
    assert or_gate(0, 0) == 0

def test_or_gate_zero_and_one():
    """Test the OR gate when one input is 0 and the other is 1."""
    assert or_gate(0, 1) == 1

def test_or_gate_one_and_zero():
    """Test the OR gate when one input is 1 and the other is 0."""
    assert or_gate(1, 0) == 1

def test_or_gate_one_and_one():
    """Test the OR gate when both inputs are 1."""
    assert or_gate(1, 1) == 1

def test_or_gate_boundary_case_zero():
    """Test the OR gate with zero and zero inputs."""
    assert or_gate(0, 0) == 0

def test_or_gate_boundary_case_one():
    """Test the OR gate with one and one inputs."""
    assert or_gate(1, 1) == 1

def test_or_gate_mixed_inputs():
    """Test the OR gate with mixed inputs (0 and 1)."""
    assert or_gate(0, 1) == 1
    assert or_gate(1, 0) == 1