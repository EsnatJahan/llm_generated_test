from itertools import combinations_with_replacement
import pytest
from source_module import solution

def test_solution_known_value_171():
    """Test solution with limit 171, expecting the known correct value 42336."""
    assert solution(171) == 42336

def test_solution_known_value_50():
    """Test solution with limit 50, expecting the known correct value 12577."""
    assert solution(50) == 12577

def test_solution_limit_below_min_possible_checkout():
    """Test case where the limit is very low, expecting 0 checkouts."""
    # The smallest possible checkout involves the smallest double (D1=2) and two zeros (0, 0)
    # Smallest possible total is 2 + 0 + 0 = 2.
    assert solution(1) == 0

def test_solution_limit_at_minimum_possible_checkout():
    """Test case where the limit is exactly the minimum possible checkout total (2)."""
    # The smallest possible checkout is D1 + 0 + 0 = 2.
    # Since the condition is checkout_total < limit, if limit=2, no checkouts should be counted.
    assert solution(2) == 0

def test_solution_limit_just_above_minimum_possible_checkout():
    """Test case where the limit is just above the minimum possible checkout total (3)."""
    # If limit=3, only checkouts where total < 3 are counted. Since min total is 2, only 1 checkout (D1 + 0 + 0) should count.
    # However, the logic iterates over doubles first.
    # Doubles start at D1=2. If double=2, throw1=0, throw2=0, total=2. 2 < 3, so count increases.
    assert solution(3) == 1

def test_solution_limit_for_single_double_checkout():
    """Test a limit that only allows the smallest double checkout (D1 + 0 + 0 = 2)."""
    # If limit=3, we expect 1 (D1 + 0 + 0)
    assert solution(3) == 1

def test_solution_limit_for_double_double_checkout():
    """Test a limit that allows the smallest double double checkout (D1 + D1 + 0 = 4)."""
    # If limit=5, we expect checkouts totaling 2 and 4.
    # Total 2: D1 + 0 + 0 (1 way)
    # Total 4: D1 + D1 + 0 (1 way)
    # Total 2: D1 + 0 + D1 (This is covered by combinations_with_replacement, order doesn't matter for throws)
    # Let's trace the logic:
    # doubles = [2, 4, 6, ..., 42, 50]
    # If double=2: (0, 0) -> total=2. 2 < 5. Count=1. (D1 + 0 + 0)
    # If double=4: (0, 0) -> total=4. 4 is not < 5.
    # If double=2: (2, 0) -> total=4. 4 is not < 5.
    # If double=2: (2, 2) -> total=6. 6 is not < 5.
    # If double=2: (0, 2) -> total=4. 4 is not < 5.
    # If double=2: (2, 2) -> total=6.
    # If double=2: (2, 0) -> total=4.
    # If double=2: (0, 0) -> total=2. Count=1.
    # If double=4: (0, 0) -> total=4.
    # If double=4: (0, 2) -> total=6.
    # If double=4: (2, 2) -> total=8.
    # If limit=5, only total=2 counts.
    assert solution(5) == 1

def test_solution_limit_for_double_double_checkout_boundary():
    """Test a limit that includes the smallest double double checkout (D1 + D1 + 0 = 4)."""
    # If limit=5,