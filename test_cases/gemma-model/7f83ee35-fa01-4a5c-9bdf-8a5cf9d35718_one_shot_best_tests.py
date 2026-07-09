import math
import pytest
from source_module import gauss_easter
from datetime import datetime, timezone, timedelta

def test_gauss_easter_known_values():
    """Test gauss_easter with known correct values from documentation."""
    expected_2007 = datetime(2007, 4, 8, 0, 0, tzinfo=timezone.utc)
    assert gauss_easter(2007) == expected_2007

    expected_2008 = datetime(2008, 3, 23, 0, 0, tzinfo=timezone.utc)
    assert gauss_easter(2008) == expected_2008

    expected_2020 = datetime(2020, 4, 12, 0, 0, tzinfo=timezone.utc)
    assert gauss_easter(2020) == expected_2020

    expected_2021 = datetime(2021, 4, 4, 0, 0, tzinfo=timezone.utc)
    assert gauss_easter(2021) == expected_2021

def test_gauss_easter_boundary_case_year_1900():
    """Test gauss_easter for a year near a century boundary (1900)."""
    # Based on the formula, we test a year that might hit specific modulo conditions.
    # We rely on the function's internal logic for this, checking for a valid datetime object.
    result = gauss_easter(1900)
    assert isinstance(result, datetime)
    assert result.year == 1900
    assert result.tzinfo == timezone.utc

def test_gauss_easter_year_cycle_check():
    """Test consecutive years to ensure the calculation progresses correctly."""
    # Test a year just before a known value
    result_2006 = gauss_easter(2006)
    assert isinstance(result_2006, datetime)
    assert result_2006.year == 2006

    # Test a year just after a known value
    result_2009 = gauss_easter(2009)
    assert isinstance(result_2009, datetime)
    assert result_2009.year == 2009
    
    # Ensure the result is a valid date (e.g., not in the future or impossible date)
    assert result_2009.month in [3, 4]