import pytest
from source_module import or_gate

def test_or_gate_both_zero():
    """Test the OR gate when both inputs are 0, expecting 0."""
    assert or_gate(0, 0) == 0

def test_or_gate_first_zero_second_one():
    """Test the OR gate when the first input is 0 and the second is 1, expecting 1."""
    assert or_gate(0, 1) == 1

def test_or_gate_first_one_second_zero():
    """Test the OR gate when the first input is 1 and the second is 0, expecting 1."""
    assert or_gate(1, 0) == 1

def test_or_gate_both_one():
    """Test the OR gate when both inputs are 1, expecting 1."""
    assert or_gate(1, 1) == 1

def test_or_gate_one_zero():
    """Test the OR gate with one input being 1 and the other being 0."""
    # This covers the cases (1, 0) and (0, 1) again, ensuring robustness
    assert or_gate(1, 0) == 1
    assert or_gate(0, 1) == 1

def test_or_gate_negative_inputs_as_zero():
    """
    Test the OR gate with negative inputs. Since the implementation uses .count(1),
    negative numbers will not count as 1, effectively treating them as 0 for the purpose
    of this specific implementation logic (which relies on integer inputs).
    """
    # Based on the implementation: int((input_1, input_2).count(1) != 0)
    # If input_1 = -1, input_2 = 0, tuple is (-1, 0). count(1) is 0. Result is False (0).
    assert or_gate(-1, 0) == 0
    assert or_gate(0, -5) == 0
    assert or_gate(-1, -1) == 0