import httpx
from rich import console
from rich import box
from rich import table
import pytest
from datetime import datetime, date, timezone
from source_module import years_old, get_forbes_real_time_billionaires, display_billionaires

# Define constants based on source code for testing context
TODAY_DATE = date(2024, 1, 12)
# The source code uses UTC for TODAY, but years_old handles date objects.
# We need to simulate the environment or use the provided TODAY_DATE for deterministic tests.

# --- Tests for years_old ---

def test_years_old_known_case_1():
    """Test years_old with a known case resulting in 64 years."""
    birth_timestamp = datetime(1959, 11, 20).timestamp()
    expected_age = 64
    actual_age = years_old(birth_timestamp=birth_timestamp, today=TODAY_DATE)
    assert actual_age == expected_age

def test_years_old_known_case_2():
    """Test years_old with a known case resulting in 53 years."""
    birth_timestamp = datetime(1970, 2, 13).timestamp()
    expected_age = 53
    actual_age = years_old(birth_timestamp=birth_timestamp, today=TODAY_DATE)
    assert actual_age == expected_age

def test_years_old_boundary_case_birthday_is_today():
    """Test years_old when the birth date is exactly today's date (should be 0)."""
    # Birth on 2024-01-12
    birth_timestamp = datetime(TODAY_DATE.year, TODAY_DATE.month, TODAY_DATE.day, tzinfo=timezone.utc).timestamp()
    expected_age = 0
    actual_age = years_old(birth_timestamp=birth_timestamp, today=TODAY_DATE)
    assert actual_age == expected_age

def test_years_old_boundary_case_birthday_is_tomorrow():
    """Test years_old when the birth date is tomorrow (should be age - 1)."""
    # Birth on 2024-01-13
    birth_timestamp = datetime(TODAY_DATE.year, TODAY_DATE.month, TODAY_DATE.day + 1, tzinfo=timezone.utc).timestamp()
    expected_age = -1 # Since (today.month, today.day) < (birth_date.month, birth_date.day) will be True
    actual_age = years_old(birth_timestamp=birth_timestamp, today=TODAY_DATE)
    assert actual_age == expected_age

def test_years_old_boundary_case_birthday_is_last_day_of_month():
    """Test years_old when the birth day is the last day of the month (should be correct calculation)."""
    # Birth on 2024-01-31
    birth_timestamp = datetime(TODAY_DATE.year, TODAY_DATE.month, 31, tzinfo=timezone.utc).timestamp()
    # Today is Jan 12. Birth is Jan 31. (1, 12) < (1, 31) is True. Age = (2024-2024) - 1 = -1
    expected_age = -1
    actual_age = years_old(birth_timestamp=birth_timestamp, today=TODAY_DATE)
    assert actual_age == expected_age

def test_years_old_with_none_today_uses_default_today():
    """Test years_old when today is None, ensuring it defaults to TODAY."""
    birth_timestamp = datetime(1959, 11, 20).timestamp()
    expected_age = 64
    # Since TODAY is defined globally in source_module, this tests the default path
    actual_age = years_old(birth_timestamp=birth_timestamp, today=None)
    assert actual_age == expected_age

# --- Tests for get_forbes_real_time_billionaires ---

# --- New tests from Iteration 2 ---
import httpx
from rich import console
from rich import box
from rich import table
import pytest
from unittest.mock import patch
from datetime import date, datetime, timezone
from source_module import *

# FIX: The previous test failed because the branch where 'today' is None was not fully covered or the logic for default 'today' was not explicitly tested against the known behavior.
def test_years_old_with_none_today_uses_default_today():
    """
    Test years_old when today is None, ensuring it defaults to TODAY.date() and calculates correctly.
    This covers the failing test case from the previous run.
    """
    # Setup: Use the known TODAY from the module for deterministic testing
    test_today = TODAY.date()
    
    # Test case derived from doctest: years_old(birth_timestamp=datetime(1959, 11, 20).timestamp(), today=today) == 64
    birth_ts_1 = datetime(1959, 11, 20).timestamp()
    expected_1 = 64
    result_1 = years_old(birth_timestamp=birth_ts_1, today=None)
    assert result_1 == expected_1

    # Test case derived from doctest: years_old(birth_timestamp=datetime(1970, 2, 13).timestamp(), today=today) == 53
    birth_ts_2 = datetime(1970, 2, 13).timestamp()
    expected_2 = 53
    result_2 = years_old(birth_timestamp=birth_ts_2, today=None)
    assert result_2 == expected_2


# FIX: Adding tests to explicitly cover the logic branches related to month/day comparison, which are crucial for branch coverage.
def test_years_old_branch_month_day_comparison_less_than():
    """
    Test the branch where (today.month, today.day) < (birth_date.month, birth_date.day) is True,
    which results in subtracting 1 from the year difference.
    """
    # Setup: Today is Jan 12, 2024 (from doctest)
    today = date(2024, 1, 12)
    
    # Birth date: Feb 13, 1970. (1 < 12) is True, so age should be (2024-1970) - 1 = 53
    birth_ts = datetime(1970, 2, 13).timestamp()
    expected = 53
    result = years_old(birth_timestamp=birth_ts, today=today)
    assert result == expected

def test_years_old_branch_month_day_comparison_greater_than_or_equal():
    """
    Test the branch where (today.month, today.day) >= (birth_date.month, birth_date.day) is False,
    which results in the standard year difference.
    """
    # Setup: Today is Jan 12, 2024 (from doctest)
    today = date(2024, 1, 12)
    
    # Birth date: Dec 31, 1958. (1 < 12) is True, wait, let's pick a case where today's month/day is greater or equal.
    # Birth date: Jan 10, 1959. (1 < 1) is False. Age should be 2024 - 1959 = 15
    birth_ts = datetime(1959, 1, 10).timestamp()
    expected = 15
    result = years_old(birth_timestamp=birth_ts, today=today)
    assert result == expected

# FIX: Covering the logic for the specific boundary condition mentioned in the doctest: all(years_old(datetime(today.year - i, 1, 12).timestamp(), today=today) == i)
def test_years_old_all_year_boundary_condition():
    """
    Test the property that years_old(date(Y-i, 1, 12), today=date(Y, 1, 12)) == i.
    This ensures the calculation handles the boundary correctly for the month/day comparison.
    """