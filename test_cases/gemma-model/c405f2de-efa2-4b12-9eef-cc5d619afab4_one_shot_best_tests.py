import pytest
from source_module import and_gate, n_input_and_gate


def test_and_gate_all_zeros():
    """Test and_gate when both inputs are 0."""
    assert and_gate(0, 0) == 0

def test_and_gate_one_zero():
    """Test and_gate when one input is 0."""
    assert and_gate(0, 1) == 0
    assert and_gate(1, 0) == 0

def test_and_gate_all_ones():
    """Test and_gate when both inputs are 1."""
    assert and_gate(1, 1) == 1

def test_and_gate_mixed_inputs():
    """Test and_gate with mixed inputs (0 and 1)."""
    assert and_gate(0, 1) == 0
    assert and_gate(1, 0) == 0

def test_n_input_and_gate_mixed_inputs():
    """Test n_input_and_gate with a list containing zeros."""
    assert n_input_and_gate([1, 0, 1, 1, 0]) == 0
    assert n_input_and_gate([0, 1, 1]) == 0

def test_n_input_and_gate_all_ones():
    """Test n_input_and_gate when all inputs are 1."""
    assert n_input_and_gate([1, 1, 1, 1, 1]) == 1

def test_n_input_and_gate_mixed_inputs_with_zero():
    """Test n_input_and_gate when there is at least one zero."""
    assert n_input_and_gate([1, 1, 0, 1]) == 0
    assert n_input_and_gate([0, 0, 0]) == 0

def test_n_input_and_gate_single_input_one():
    """Test n_input_and_gate with a single input of 1."""
    assert n_input_and_gate([1]) == 1

def test_n_input_and_gate_single_input_zero():
    """Test n_input_and_gate with a single input of 0."""
    assert n_input_and_gate([0]) == 0