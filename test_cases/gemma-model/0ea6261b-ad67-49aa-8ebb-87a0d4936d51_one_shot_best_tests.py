from __future__ import annotations
import pytest
from source_module import *
from source_module import *

def test_coulombs_law_force_is_zero():
    """Test case where force is 0, expecting the force calculation."""
    expected = {'force': 33705.0}
    result = couloumbs_law(force=0, charge1=3, charge2=5, distance=2000)
    assert result == expected

def test_coulombs_law_distance_is_zero():
    """Test case where distance is 0, expecting the distance calculation."""
    expected = {'distance': 116112.01488218177}
    result = couloumbs_law(force=10, charge1=3, charge2=5, distance=0)
    assert result == expected

def test_coulombs_law_charge1_is_zero():
    """Test case where charge1 is 0, expecting charge1 calculation."""
    expected = {'charge1': 0.0008900756564307966}
    result = couloumbs_law(force=10, charge1=0, charge2=5, distance=2000)
    assert result == expected

def test_coulombs_law_charge2_is_zero():
    """Test case where charge2 is 0, expecting charge2 calculation."""
    # Calculation check: charge2 = |force| * distance^2 / (COULOMBS_CONSTANT * charge1)
    # charge2 = 10 * 2000^2 / (8.988e9 * 3) = 4e7 / 2.6964e10 approx 0.00148
    # Let's calculate the expected value based on the formula:
    # charge2 = 10 * (2000**2) / (8.988e9 * 3)
    expected_charge2 = 10 * (2000**2) / (COULOMBS_CONSTANT * 3)
    result = couloumbs_law(force=10, charge1=3, charge2=0, distance=2000)
    assert result == {'charge2': expected_charge2}

def test_coulombs_law_all_arguments_are_zero_raises_error():
    """Test case where all arguments are zero, expecting ValueError."""
    with pytest.raises(ValueError, match="One and only one argument must be 0"):
        coulombs_law(force=0, charge1=0, charge2=0, distance=0)

def test_coulombs_law_two_arguments_are_zero_raises_error():
    """Test case where exactly two arguments are zero (e.g., force=0, charge1=0)."""
    with pytest.raises(ValueError, match="One and only one argument must be 0"):
        coulombs_law(force=0, charge1=0, charge2=5, distance=2000)

def test_coulombs_law_negative_distance_raises_error():
    """Test case where distance is negative, expecting ValueError."""
    with pytest.raises(ValueError, match="Distance cannot be negative"):
        coulombs_law(force=0, charge1=3, charge2=5, distance=-2000)

def test_coulombs_law_negative_charge_raises_error():
    """
    Test case where charge1 is negative. The code uses abs(charge1 * charge2) for charge_product,
    but the logic relies on the specific zero check.
    If charge1 is negative, it should still work unless it triggers the zero count check incorrectly.
    We test a case where charge1 is negative but not zero.
    """
    # Test case where charge1 is negative but not zero, and force is zero
    # charge_product = abs(-3 * 5) = 15
    # force = COULOMBS_CONSTANT * 15 / (2000**2) = 8.988e9 * 15 / 4e6 = 33.69

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import *

def test_coulombs_law_force_is_zero_doc_truth():
    """
    Test case derived from doctest: couloumbs_law(force=0, charge1=3, charge2=5, distance=2000)
    Expected result: {'force': 33705.0}
    """
    result = couloumbs_law(force=0, charge1=3, charge2=5, distance=2000)
    expected = {'force': 33705.0}
    assert result == expected

def test_coulombs_law_distance_is_zero_doc_truth():
    """
    Test case derived from doctest: couloumbs_law(force=10, charge1=3, charge2=5, distance=0)
    Expected result: {'distance': 116112.01488218177}
    """
    result = couloumbs_law(force=10, charge1=3, charge2=5, distance=0)
    expected = {'distance': 116112.01488218177}
    assert result == expected

def test_coulombs_law_charge1_is_zero_doc_truth():
    """
    Test case derived from doctest: couloumbs_law(force=10, charge1=0, charge2=5, distance=2000)
    Expected result: {'charge1': 0.0008900756564307966}
    """
    result = couloumbs_law(force=10, charge1=0, charge2=5, distance=2000)
    expected = {'charge1': 0.0008900756564307966}
    assert result == expected

def test_coulombs_law_all_arguments_are_zero_raises_error():
    """
    Test case for the case where all arguments are zero, which should raise ValueError
    based on the doctest: couloumbs_law(force=0, charge1=0, charge2=0, distance=0)
    This tests the condition: (force, charge1, charge2, distance).count(0) != 1
    """
    with pytest.raises(ValueError, match="One and only one argument must be 0"):
        couloumbs_law(force=0, charge1=0, charge2=0, distance=0)

def test_coulombs_law_two_arguments_are_zero_raises_error():
    """
    Test case for the case where exactly two arguments are zero (e.g., force=0, charge1=0, charge2=5, distance=2000).
    This should trigger the ValueError: "One and only one argument must be 0".
    This covers the branch leading to the final raise ValueError.
    """
    with pytest.raises(ValueError, match="One and only one argument must be 0"):
        # force=0, charge1=0, charge2=5, distance=2000 (Two zeros)
        couloumbs_law(force=0, charge1=0, charge2=5, distance=2000)

def test_coulombs_law_negative_distance_raises_error():
    """
    Test case derived from doctest: couloumbs_law(force=0, charge1=3, charge2=5, distance=-2000)
    Expected result: ValueError: Distance cannot be negative
    """
    with pytest.raises(ValueError, match="Distance cannot be negative"):
        couloumbs_law(force=0, charge1=3, charge2=5, distance=-2000)

# FIX: This test covers the path where distance == 0, which is the final elif branch.