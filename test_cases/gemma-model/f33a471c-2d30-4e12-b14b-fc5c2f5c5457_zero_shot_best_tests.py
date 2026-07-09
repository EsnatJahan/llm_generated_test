import pytest
from source_module import nimply_gate

def test_nimply_gate_case_0_0():
    """Test the NIMPLY gate with inputs (0, 0). Expected output is 0."""
    assert nimply_gate(0, 0) == 0

def test_nimply_gate_case_0_1():
    """Test the NIMPLY gate with inputs (0, 1). Expected output is 0."""
    assert nimply_gate(0, 1) == 0

def test_nimply_gate_case_1_0():
    """Test the NIMPLY gate with inputs (1, 0). Expected output is 1."""
    assert nimply_gate(1, 0) == 1

def test_nimply_gate_case_1_1():
    """Test the NIMPLY gate with inputs (1, 1). Expected output is 0."""
    assert nimply_gate(1, 1) == 0

def test_nimply_gate_boundary_case_0_0():
    """Test the boundary case where both inputs are 0."""
    assert nimply_gate(0, 0) == 0

def test_nimply_gate_boundary_case_0_1():
    """Test the boundary case where input_1 is 0 and input_2 is 1."""
    assert nimply_gate(0, 1) == 0

def test_nimply_gate_boundary_case_1_0():
    """Test the boundary case where input_1 is 1 and input_2 is 0."""
    assert nimply_gate(1, 0) == 1

def test_nimply_gate_boundary_case_1_1():
    """Test the boundary case where both inputs are 1."""
    assert nimply_gate(1, 1) == 0