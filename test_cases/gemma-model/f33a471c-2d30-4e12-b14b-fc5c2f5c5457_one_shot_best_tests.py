import pytest
from source_module import nimply_gate

def test_nimply_gate_case_0_0():
    """Test the NIMPLY gate with inputs (0, 0)."""
    assert nimply_gate(0, 0) == 0

def test_nimply_gate_case_0_1():
    """Test the NIMPLY gate with inputs (0, 1)."""
    assert nimply_gate(0, 1) == 0

def test_nimply_gate_case_1_0():
    """Test the NIMPLY gate with inputs (1, 0)."""
    assert nimply_gate(1, 0) == 1

def test_nimply_gate_case_1_1():
    """Test the NIMPLY gate with inputs (1, 1)."""
    assert nimply_gate(1, 1) == 0

def test_nimply_gate_input_0_0():
    """Test the NIMPLY gate when both inputs are 0."""
    assert nimply_gate(0, 0) == 0

def test_nimply_gate_input_0_1():
    """Test the NIMPLY gate when input 1 is 0 and input 2 is 1."""
    assert nimply_gate(0, 1) == 0

def test_nimply_gate_input_1_0():
    """Test the NIMPLY gate when input 1 is 1 and input 2 is 0."""
    assert nimply_gate(1, 0) == 1

def test_nimply_gate_input_1_1():
    """Test the NIMPLY gate when both inputs are 1."""
    assert nimply_gate(1, 1) == 0