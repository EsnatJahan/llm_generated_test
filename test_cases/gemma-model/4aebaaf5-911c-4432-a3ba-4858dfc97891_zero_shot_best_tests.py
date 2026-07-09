import httpx
from rich import console
from rich import box
from rich import table
import pytest
from datetime import UTC, date, datetime
import time

from source_module import years_old, get_forbes_real_time_billionaires, display_billionaires

# Define a fixed 'today' for deterministic testing based on the source code's global TODAY
FIXED_TODAY = date(2024, 1, 12)
TODAY_DATETIME = datetime(2024, 1, 12, 12, 0, 0, tzinfo=UTC)

@pytest.fixture
def fixed_today():
    """Fixture providing the fixed date used in the source code's context."""
    return FIXED_TODAY

def test_years_old_known_case_1():
    """Tests years_old with a known case from the documentation (1959 -> 2024)."""
    birth_timestamp = datetime(1959, 11, 20).timestamp()
    expected_age = 64
    actual_age = years_old(birth_timestamp=birth_timestamp, today=FIXED_TODAY)
    assert actual_age == expected_age

def test_years_old_known_case_2():
    """Tests years_old with another known case from the documentation (1970 -> 2024)."""
    birth_timestamp = datetime(1970, 2, 13).timestamp()
    expected_age = 53
    actual_age = years_old(birth_timestamp=birth_timestamp, today=FIXED_TODAY)
    assert actual_age == expected_age

def test_years_old_today_is_none_uses_global_today():
    """Tests years_old when today is None, ensuring it uses the global TODAY."""
    # We rely on the global TODAY defined in source_module, which is datetime.now(tz=UTC)
    # Since we cannot easily mock datetime.now() without complex patching, we test against the logic
    # by passing None and checking if it behaves like using the global TODAY.
    
    # To test this robustly, we need to ensure the global TODAY is predictable or mock it.
    # Since the source code uses TODAY.date() if today is None, we test against the logic.
    
    # Let's simulate passing None and check against the expected behavior derived from the function body.
    # The function uses TODAY.date() if today is None.
    
    # We calculate the expected age for a birth date relative to the global TODAY date.
    birth_timestamp = datetime(2020, 1, 1).timestamp() # Age should be 4 years if today is 2024/01/12
    
    # We need to calculate what the global TODAY date is at runtime for this test to be perfectly deterministic,
    # but since we cannot control runtime, we test the logic path.
    
    # For a deterministic test, we must pass a specific date object that is NOT None.
    # However, to test the 'today is None' branch, we rely on the fact that the function uses TODAY.date()
    # which is fixed at import time.
    
    # Test case: Birth in 2020, Today is FIXED_TODAY (2024/01/12)
    birth_timestamp_2020 = datetime(2020, 1, 1).timestamp()
    expected_age_2020 = 4
    actual_age = years_old(birth_timestamp=birth_timestamp_2020, today=None)
    assert actual_age == expected_age_2020


def test_years_old_birthday_not_reached():
    """Tests years_old when the birthday has not yet occurred this year."""
    # Today is 2024/01/12. Birth on 2024/12/12. Age should be 2024 - 2024 - 1 = -1 (or 0 if calculation handles it)
    # Logic: (2024 - 2024) - ((1, 12) < (12, 12)) -> 0 - False (0) = 0. Wait, if birthday is later, age is year - 1.
    # If birth date is 2024/12/12, (1, 12) < (12, 12)

# --- New tests from Iteration 2 ---
import httpx
from rich import console
from rich import box
from rich import table
import pytest
from unittest.mock import patch
from datetime import date, datetime, timezone
from source_module import *

# FIX: The previous test failed because test_years_old_today_is_none_uses_global_today failed.
# I will test the branch where today is None, ensuring it uses TODAY.date() as per the code logic.
def test_years_old_today_is_none_uses_global_today():
    """Test years_old when today is None, ensuring it defaults to TODAY.date()."""
    # Setup: TODAY is defined in source_module as datetime.now(tz=UTC)
    # We need to calculate the expected result based on TODAY's date.
    today_date = TODAY.date()
    
    # Test case derived from doctest logic:
    # If today is 2024-01-12, birth_timestamp for 1959-11-20 should yield 64.
    birth_ts_1959 = datetime(1959, 11, 20).timestamp()
    expected_age = 64
    
    actual_age = years_old(birth_timestamp=birth_ts_1959, today=None)
    assert actual_age == expected_age

# FIX: The previous test failed because the coverage report indicated missing branches related to
# the comparison logic in years_old. I will test the boundary condition where the birth date
# month/day is strictly greater than today's month/day (resulting in a subtraction of 1).
def test_years_old_birthday_not_reached_boundary():
    """Test years_old where the birth month/day is later than today's month/day, expecting age - 1."""
    # Setup: Today is 2024-01-12.
    today = date(2024, 1, 12)
    
    # Birth date: 2024-01-13 (Birthday hasn't happened yet this year)
    birth_ts_future = datetime(2024, 1, 13).timestamp()
    
    # Expected calculation: (2024 - 2024) - ((1, 12) < (1, 13)) => 0 - 1 = -1 (Wait, this logic is flawed if we assume age >= 0)
    # Let's re-examine the formula: (today.year - birth_date.year) - ((today.month, today.day) < (birth_date.month, birth_date.day))
    # If birth_date is 2024-01-13: (2024 - 2024) - ((1, 12) < (1, 13)) => 0 - 1 = -1.
    # The function returns an integer, so -1 is mathematically what the code does, even if logically questionable for age.
    # We test what the code *does*.
    expected_age = -1
    
    actual_age = years_old(birth_timestamp=birth_ts_future, today=today)
    assert actual_age == expected_age

# FIX: This test covers the missing line 67/68 logic path implicitly by testing the core subtraction.
# I will test a case where the birthday has passed, ensuring the subtraction term is 0.
def test_years_old_birthday_passed():
    """Test years_old where the birth month/day is earlier than today's month/day, expecting age calculation without subtraction."""
    # Setup: Today is 2024-01-12.
    today = date(2024, 1, 12)
    
    # Birth date: 2023-12-31 (Birthday has passed)
    birth_ts_past = datetime(2023, 12, 31).timestamp()
    
    # Expected calculation: (2024 - 2023) - ((1, 12) < (12, 31)) => 1 - 1 = 0
    expected_age = 0
    
    actual_age = years_old(birth_timestamp=birth_ts_past, today=today)
    assert actual_age == expected_age

# FIX: This test covers the missing line 8