import pytest
from source_module import get_week_day

def test_get_week_day_known_values():
    """Tests get_week_day against known correct values from documentation."""
    assert get_week_day(2020, 10, 24) == 'Saturday'
    assert get_week_day(2017, 10, 24) == 'Tuesday'
    assert get_week_day(2019, 5, 3) == 'Friday'
    assert get_week_day(1970, 9, 16) == 'Wednesday'
    assert get_week_day(1870, 8, 13) == 'Saturday'
    assert get_week_day(2040, 3, 14) == 'Wednesday'

def test_get_week_day_boundary_month():
    """Tests get_week_day for boundary month values (January and December)."""
    # Test January (month=1)
    # Using 2020, 1, 1 (Wednesday)
    assert get_week_day(2020, 1, 1) == 'Wednesday'
    # Test December (month=12)
    # Using 2020, 12, 31 (Tuesday)
    assert get_week_day(2020, 12, 31) == 'Tuesday'

def test_get_week_day_boundary_day():
    """Tests get_week_day for boundary day values (1 and 31)."""
    # Test day = 1
    # Using 2020, 10, 1 (Sunday)
    assert get_week_day(2020, 10, 1) == 'Sunday'
    # Test day = 31 (assuming valid date for the algorithm)
    # Using 2020, 10, 31 (Tuesday)
    assert get_week_day(2020, 10, 31) == 'Tuesday'

def test_get_week_day_leap_year_handling():
    """Tests behavior around leap year logic (checking if DOOMSDAY_LEAP is used)."""
    # 2000 is a leap year (divisible by 400)
    # 2000, 3, 1 (Wednesday)
    assert get_week_day(2000, 3, 1) == 'Wednesday'
    # 2004 is a leap year (divisible by 4 but not 400)
    # 2004, 3, 1 (Thursday)
    assert get_week_day(2004, 3, 1) == 'Thursday'

def test_get_week_day_non_leap_year_handling():
    """Tests behavior around non-leap year logic (checking if DOOMSDAY_NOT_LEAP is used)."""
    # 2021 is not a leap year
    # 2021, 3, 1 (Wednesday)
    assert get_week_day(2021, 3, 1) == 'Wednesday'
    # 2023 is not a leap year
    # 2023, 3, 1 (Friday)
    assert get_week_day(2023, 3, 1) == 'Friday'

def test_get_week_day_century_boundary():
    """Tests boundary conditions around century changes (e.g., year 1999 vs 2000)."""
    # Year 1999 (Century 19)
    # 1999, 10, 24 (Saturday)
    assert get_week_day(1999, 10, 24) == 'Saturday'
    # Year 2000 (Century 20, leap year)
    # 2000, 10, 24 (Tuesday)
    assert get_week_day(2000, 10, 24) == 'Tuesday'

def test_get_week_day_year_format_assertion_failure():
    """Tests that the function raises an AssertionError for invalid year format (too short)."""