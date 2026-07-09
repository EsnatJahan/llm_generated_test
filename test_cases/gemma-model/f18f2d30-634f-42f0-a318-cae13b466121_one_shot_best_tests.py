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
    """Test the NAND gate with both inputs being 1, expecting 0."""
    assert nand_gate(1, 1) == 0

def test_nand_gate_zero_zero_type_check():
    """Test that the output type for (0, 0) is an integer."""
    assert isinstance(nand_gate(0, 0), int)

def test_nand_gate_mixed_inputs():
    """Test the NAND gate with mixed inputs (0 and 1)."""
    # Test (1, 0) again for robustness, although covered above, ensures logic holds
    assert nand_gate(1, 0) == 1
    # Test (0, 1) again
    assert nand_gate(0, 1) == 1