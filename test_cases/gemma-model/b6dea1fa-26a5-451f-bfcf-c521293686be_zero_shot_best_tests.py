import pytest
from source_module import xnor_gate

def test_xnor_gate_both_inputs_zero():
    """Test xnor_gate when both inputs are 0, expecting 1 based on doctest."""
    assert xnor_gate(0, 0) == 1

def test_xnor_gate_input_zero_input_one():
    """Test xnor_gate when inputs are 0 and 1, expecting 0 based on doctest."""
    assert xnor_gate(0, 1) == 0

def test_xnor_gate_input_one_input_zero():
    """Test xnor_gate when inputs are 1 and 0, expecting 0 based on doctest."""
    assert xnor_gate(1, 0) == 0

def test_xnor_gate_both_inputs_one():
    """Test xnor_gate when both inputs are 1, expecting 1 based on doctest."""
    assert xnor_gate(1, 1) == 1

def test_xnor_gate_negative_inputs():
    """Test xnor_gate with negative integer inputs. Since the logic is based on equality,
    (-1, -1) should yield 1, and (-1, 0) should yield 0."""
    # Test case: input_1 == input_2 (should be 1)
    assert xnor_gate(-5, -5) == 1
    # Test case: input_1 != input_2 (should be 0)
    assert xnor_gate(-5, 0) == 0
    assert xnor_gate(10, -10) == 1
    assert xnor_gate(10, 11) == 0

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import xnor_gate

def test_xnor_gate_boundary_case_zero_zero():
    # FIX: The previous failing test involved negative inputs. This test covers the boundary case where both inputs are 0, which is explicitly defined in the docstring.
    assert xnor_gate(0, 0) == 1

def test_xnor_gate_boundary_case_one_one():
    # FIX: This test covers the boundary case where both inputs are 1, which is explicitly defined in the docstring.
    assert xnor_gate(1, 1) == 1

def test_xnor_gate_boundary_case_zero_one():
    # FIX: This test covers the case where inputs are different (0 and 1), which should result in 0 according to the truth table.
    assert xnor_gate(0, 1) == 0

def test_xnor_gate_boundary_case_one_zero():
    # FIX: This test covers the case where inputs are different (1 and 0), which should result in 0 according to the truth table.
    assert xnor_gate(1, 0) == 0

def test_xnor_gate_negative_inputs():
    # FIX: The previous failure occurred with negative inputs. The logic is based on equality (input_1 == input_2).
    # If input_1 = -1 and input_2 = -1, they are equal, so the result should be 1.
    assert xnor_gate(-1, -1) == 1
    # If input_1 = -1 and input_2 = 0, they are not equal, so the result should be 0.
    assert xnor_gate(-1, 0) == 0
    # If input_1 = 0 and input_2 = -1, they are not equal, so the result should be 0.
    assert xnor_gate(0, -1) == 0

def test_xnor_gate_large_positive_inputs():
    # FIX: Testing with larger positive integers to ensure the comparison logic holds for larger numbers.
    assert xnor_gate(1000, 1000) == 1
    assert xnor_gate(500, 500) == 1
    assert xnor_gate(1000, 999) == 0