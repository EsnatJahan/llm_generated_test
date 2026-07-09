import pytest
from source_module import nand_gate

def test_nand_gate_zero_zero():
    """Test the NAND gate with both inputs being 0."""
    assert nand_gate(0, 0) == 1

def test_nand_gate_zero_one():
    """Test the NAND gate with input 1 being 0 and input 2 being 1."""
    assert nand_gate(0, 1) == 1

def test_nand_gate_one_zero():
    """Test the NAND gate with input 1 being 1 and input 2 being 0."""
    assert nand_gate(1, 0) == 1

def test_nand_gate_one_one():
    """Test the NAND gate with both inputs being 1 (should result in 0)."""
    assert nand_gate(1, 1) == 0

def test_nand_gate_zero_zero_boundary():
    """Test the boundary case where both inputs are 0."""
    assert nand_gate(0, 0) == 1

def test_nand_gate_zero_one_boundary():
    """Test the boundary case where one input is 0 and the other is 1."""
    assert nand_gate(0, 1) == 1

def test_nand_gate_one_zero_boundary():
    """Test the boundary case where one input is 1 and the other is 0."""
    assert nand_gate(1, 0) == 1

def test_nand_gate_one_one_boundary():
    """Test the boundary case where both inputs are 1."""
    assert nand_gate(1, 1) == 0