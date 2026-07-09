import pytest
from source_module import and_gate, n_input_and_gate

def test_and_gate_zero_zero():
    """Test and_gate with both inputs being 0."""
    assert and_gate(0, 0) == 0

def test_and_gate_zero_one():
    """Test and_gate with one input being 0."""
    assert and_gate(0, 1) == 0

def test_and_gate_one_zero():
    """Test and_gate with one input being 0."""
    assert and_gate(1, 0) == 0

def test_and_gate_one_one():
    """Test and_gate with both inputs being 1."""
    assert and_gate(1, 1) == 1

def test_and_gate_mixed_inputs():
    """Test and_gate with mixed inputs (0 and 1)."""
    assert and_gate(0, 1) == 0
    assert and_gate(1, 0) == 0

def test_and_gate_multiple_ones():
    """Test and_gate with multiple 1s (should result in 1)."""
    assert and_gate(1, 1) == 1

def test_and_gate_multiple_zeros():
    """Test and_gate with multiple 0s (should result in 0)."""
    assert and_gate(0, 0) == 0

def test_n_input_and_gate_mixed_inputs():
    """Test n_input_and_gate with a list containing both 0s and 1s."""
    inputs = [1, 0, 1, 1, 0]
    expected_output = 0
    assert n_input_and_gate(inputs) == expected_output

def test_n_input_and_gate_all_ones():
    """Test n_input_and_gate where all inputs are 1."""
    inputs = [1, 1, 1, 1, 1]
    expected_output = 1
    assert n_input_and_gate(inputs) == expected_output

def test_n_input_and_gate_all_zeros():
    """Test n_input_and_gate where all inputs are 0."""
    inputs = [0, 0, 0, 0]
    expected_output = 0
    assert n_input_and_gate(inputs) == expected_output

def test_n_input_and_gate_single_one():
    """Test n_input_and_gate with a single 1."""
    inputs = [0, 0, 1, 0]
    expected_output = 0
    assert n_input_and_gate(inputs) == expected_output

def test_n_input_and_gate_single_zero():
    """Test n_input_and_gate with a single 0."""
    inputs = [1, 1, 0, 1]
    expected_output = 0
    assert n_input_and_gate(inputs) == expected_output

def test_n_input_and_gate_empty_list():
    """Test n_input_and_gate with an empty list (all() on empty iterable is True)."""
    # Based on Python's all() behavior: all([]) is True.
    inputs = []
    expected_output = 1
    assert n_input_and_gate(inputs) == expected_output