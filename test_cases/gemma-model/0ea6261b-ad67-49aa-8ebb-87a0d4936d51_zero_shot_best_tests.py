from __future__ import annotations
import pytest
from source_module import *
from source_module import *

def test_coulombs_law_force_is_zero():
    """
    Tests the case where force is zero, expecting the calculated force to be returned.
    Based on doctest: couloumbs_law(force=0, charge1=3, charge2=5, distance=2000) == {'force': 33705.0}
    """
    result = couloumbs_law(force=0, charge1=3, charge2=5, distance=2000)
    assert result == {'force': 33705.0}

def test_coulombs_law_distance_is_zero():
    """
    Tests the case where distance is zero, expecting the calculated distance to be returned.
    Based on doctest: couloumbs_law(force=10, charge1=3, charge2=5, distance=0) == {'distance': 116112.01488218177}
    """
    expected_distance = 116112.01488218177
    result = couloumbs_law(force=10, charge1=3, charge2=5, distance=0)
    assert result == {'distance': expected_distance}

def test_coulombs_law_charge1_is_zero():
    """
    Tests the case where charge1 is zero, expecting the calculated charge1 to be returned.
    Based on doctest: couloumbs_law(force=10, charge1=0, charge2=5, distance=2000) == {'charge1': 0.0008900756564307966}
    """
    expected_charge1 = 0.0008900756564307966
    result = couloumbs_law(force=10, charge1=0, charge2=5, distance=2000)
    assert result == {'charge1': expected_charge1}

def test_coulombs_law_charge2_is_zero():
    """
    Tests the case where charge2 is zero, expecting the calculated charge2 to be returned.
    We test the symmetric case.
    """
    # If charge2 is 0, the calculation is: charge2 = |force| * distance^2 / (COULOMBS_CONSTANT * charge1)
    # Let's use inputs that lead to a known result or calculate expected value.
    # Using force=10, charge1=3, distance=2000
    # Expected charge2 = 10 * 2000^2 / (8.988e9 * 3) = 4e6 / (2.6964e10) approx 1.482e-4
    
    # Since there is no explicit doctest for this specific case, we calculate based on logic.
    force = 10.0
    charge1 = 3.0
    distance = 2000.0
    
    # Calculation check: |F| * d^2 / (k * Q1)
    expected_charge2 = abs(force) * (distance**2) / (COULOMBS_CONSTANT * charge1)
    
    result = couloumbs_law(force=force, charge1=charge1, charge2=0, distance=distance)
    assert result == {'charge2': expected_charge2}

def test_coulombs_law_all_arguments_non_zero():
    """
    Tests a general case where none of the inputs are zero.
    The function should raise a ValueError because the condition (force, charge1, charge2, distance).count(0) != 1 is met.
    """
    with pytest.raises(ValueError, match="One and only one argument must be 0"):
        couloumbs_law(force=10.0, charge1=3.0, charge2=5.0, distance=2000.0)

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
    assert result == {'force': 33705.0}

def test_coulombs_law_distance_is_zero_doc_truth():
    """
    Test case derived from doctest: couloumbs_law(force=10, charge1=3, charge2=5, distance=0)
    Expected result: {'distance': 116112.01488218177}
    """
    result = couloumbs_law(force=10, charge1=3, charge2=5, distance=0)
    # Using pytest.approx for floating point comparison
    assert result == {'distance': pytest.approx(116112.01488218177)}

def test_coulombs_law_charge1_is_zero_doc_truth():
    """
    Test case derived from doctest: couloumbs_law(force=10, charge1=0, charge2=5, distance=2000)
    Expected result: {'charge1': 0.0008900756564307966}
    """
    result = couloumbs_law(force=10, charge1=0, charge2=5, distance=2000)
    assert result == {'charge1': 0.0008900756564307966}

def test_coulombs_law_all_arguments_non_zero():
    """
    Test case covering the path where none of the arguments are zero, which should raise ValueError.
    This covers the final 'raise ValueError("Exactly one argument must be 0")' path.
    """
    with pytest.raises(ValueError, match="Exactly one argument must be 0"):
        couloumbs_law(force=1, charge1=1, charge2=1, distance=1)

def test_coulombs_law_all_arguments_zero_raises_error():
    """
    Test case covering the path where all arguments are zero, which should raise ValueError.
    This covers the check: if (force, charge1, charge2, distance).count(0) != 1:
    """
    with pytest.raises(ValueError, match="One and only one argument must be 0"):
        couloumbs_law(force=0, charge1=0, charge2=0, distance=0)

def test_coulombs_law_negative_distance_raises_error():
    """
    Test case derived from doctest: couloumbs_law(force=0, charge1=3, charge2=5, distance=-2000)
    Expected result: ValueError: Distance cannot be negative
    """
    with pytest.raises(ValueError, match="Distance cannot be negative"):
        couloumbs_law(force=0, charge1=3, charge2=5, distance=-2000)

# FIX: This test covers the branch where force == 0, which is line 63.
def test_coulombs_law_force_is_zero_general_case():
    """
    Test case explicitly testing the branch where force is 0, ensuring the calculation is correct.
    This covers line 63: if force == 0:
    """
    # Using the known good values: force=0, charge1=3, charge2=5, distance=2000
    expected_force = COULOMBS_CONSTANT * (3 * 5) / (2000**2)
    result = couloumbs_law(force=0, charge1=3, charge2=5, distance=2000)
    assert result == {'force': expected_force}

#