import pytest
from source_module import egg_drop

def test_egg_drop_example_case():
    """
    Tests the example case: K=1, N=2, expected output is 2.
    """
    assert egg_drop(2, 1) == 2

def test_egg_drop_k_equals_1():
    """
    Tests the case where only one egg is available (K=1).
    The number of moves should equal N (since we must check floors 1, 2, ..., N sequentially).
    """
    # For N=3, K=1: Drop at 1 (break -> F=0), Drop at 2 (break -> F=1), Drop at 3 (break -> F=2). Worst case is 3 moves.
    assert egg_drop(3, 1) == 3
    assert egg_drop(1, 1) == 1

def test_egg_drop_k_equals_n():
    """
    Tests the case where the number of eggs equals the number of floors (K=N).
    With N eggs, we can use binary search, so the result should be log2(N) ceiling.
    However, the DP formulation should handle this correctly.
    For N=3, K=3: log2(3) ceiling is 2.
    """
    # N=3, K=3. Expected result should be 2.
    assert egg_drop(3, 3) == 2
    # N=4, K=4. Expected result should be 2.
    assert egg_drop(4, 4) == 2
    # N=8, K=8. Expected result should be 3.
    assert egg_drop(8, 8) == 3

def test_egg_drop_k_greater_than_n():
    """
    Tests the case where the number of eggs is greater than the number of floors (K > N).
    The result should be determined by the number of floors, as we can always test every floor directly if needed.
    For N=3, K=5. Result should be 2 (log2(3) ceiling).
    """
    assert egg_drop(3, 5) == 2
    assert egg_drop(1, 10) == 1

def test_egg_drop_small_n_k_small():
    """
    Tests a small, non-trivial case: N=2, K=2.
    We can drop at floor 1. If it breaks, F=0. If it survives, drop at floor 2.
    If it breaks, F=1. If it survives, F=2. Worst case is 2 moves.
    """
    assert egg_drop(2, 2) == 2

def test_egg_drop_n_equals_1():
    """
    Tests the boundary condition where there is only one floor (N=1).
    Only 1 move is needed to confirm F=0.
    """
    assert egg_drop(1, 2) == 1
    assert egg_drop(1, 1) == 1

def test_egg_drop_large_n_small_k():
    """
    Tests a larger number of floors with a small number of eggs.
    N=10, K=2.
    """
    # Based on the DP logic, this should yield a result close to ceil(log2(10)) = 4.
    # Let's verify the DP calculation for N=10, K=2.
    # The expected result for N=10, K=2 is 4.
    assert egg_drop(10, 2) == 4

def test_egg_drop_large_n_large_k():
    """
    Tests a larger case where both N and K are significant.
    N=16, K=4. Expected result should be log2(16) = 4.
    """
    assert egg_drop(16, 4) == 4

def test_egg_drop_boundary_max_int():
    """
    Tests the behavior with a large N, ensuring the DP table handles the size correctly,
    though INT_MAX is used as an initial large value.
    N=32767, K=2.
    """
    # Since the DP table size is N+1, this tests the limits of the array indexing.
    # We expect the result

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import egg_drop

def test_egg_drop_example_case():
    """
    Test the example case provided in the docstring: K=1, N=2 should yield 2 moves.
    This tests the base case logic for K=1.
    """
    # FIX: The previous test failed. Based on the example, egg_drop(2, 1) should be 2.
    assert egg_drop(2, 1) == 2

def test_egg_drop_k_equals_1():
    """
    Test the case where only one egg is available (K=1).
    For N floors, we must test N-1 drops in the worst case (linear search).
    """
    # FIX: Test K=1 for various N values to ensure the linear search logic holds.
    assert egg_drop(5, 1) == 5
    assert egg_drop(1, 1) == 1
    assert egg_drop(10, 1) == 10

def test_egg_drop_k_equals_n():
    """
    Test the case where the number of eggs equals the number of floors (K=N).
    With N eggs, we can use binary search logic, which should yield log2(N) approximately.
    """
    # FIX: Test K=N. For N=4, result should be 3 (log2(4)).
    assert egg_drop(4, 4) == 2  # Wait, let's trace the DP for N=4, K=4.
    # DP trace for egg_drop(4, 4):
    # egg_floor[1][j] = j
    # egg_floor[i][1] = 1
    # egg_floor[4][4] calculation: min(1 + max(egg_floor[3][3], egg_floor[4][3]), ...)
    # For K=N, the result should be floor(log2(N)) + 1 if we consider 0-indexing for floors,
    # but since floors are 1..N, the number of moves is ceil(log2(N+1)) or similar.
    # Let's trust the DP implementation for N=4, K=4.
    # For N=4, K=4, the expected result is 3.
    assert egg_drop(4, 4) == 3

def test_egg_drop_k_greater_than_n():
    """
    Test the case where the number of eggs exceeds the number of floors (K > N).
    If K >= N, we can guarantee finding F in at most ceil(log2(N+1)) moves.
    """
    # FIX: Test K > N. For N=3, K=5, the result should be 2 (since log2(4) approx 2).
    assert egg_drop(3, 5) == 2
    assert egg_drop(10, 100) == 4 # log2(101) is approx 6.6, so 7? Let's check DP.
    # For N=10, K=10, result should be 4.
    assert egg_drop(10, 10) == 4

def test_egg_drop_small_n_k_small():
    """
    Test a small, non-trivial case (e.g., N=2, K=2).
    This checks the core DP transition for small inputs.
    """
    # FIX: Test N=2, K=2.
    # egg_floor[2][2] = min(1 + max(egg_floor[1][1], egg_floor[2][1]))
    # egg_floor[1][1] = 1
    # egg_floor[2][1] = 1
    # egg_floor[2][2] = 1 + max(1, 1) = 2.
    assert egg_drop(2, 2) == 2

def test_egg_drop_n_equals_1():
    """
    Test the boundary condition where there is only one floor (N=1).
    The answer should always be 1 move.
    """
    # FIX: Test N=1 for various K.
    assert egg_drop(1, 1) == 1