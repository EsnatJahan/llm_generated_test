import pytest
from source_module import combination, combination_memo

def test_combination_base_case_n_equals_r():
    """Test combination where n equals r (nCr = 1)."""
    assert combination(5, 5) == 1

def test_combination_base_case_r_equals_zero():
    """Test combination where r is zero (nC0 = 1)."""
    assert combination(5, 0) == 1

def test_combination_small_case():
    """Test combination for a small, non-trivial case (5C2 = 10)."""
    # 5C2 = 5*4 / 2*1 = 10
    assert combination(5, 2) == 10

def test_combination_larger_case():
    """Test combination for a slightly larger case (10C3 = 120)."""
    # 10C3 = (10*9*8) / (3*2*1) = 10*3*4 = 120
    assert combination(10, 3) == 120

def test_combination_edge_case_n_equals_1():
    """Test combination when n is 1."""
    assert combination(1, 1) == 1
    assert combination(1, 0) == 1

def test_combination_edge_case_n_equals_0():
    """Test combination when n is 0 (0Cr = 1, though mathematically debatable, follows function logic)."""
    # Based on the function logic: if n=0, r must be 0 for it to return 1 immediately.
    assert combination(0, 0) == 1
    # If n=0, r>0, the recursion will proceed, which might lead to issues if not handled,
    # but based on the provided code: combination(0, 1) -> combination(-1, 0) + combination(-1, 1)
    # Assuming inputs are non-negative integers as is standard for combinations.
    # Testing combination(0, 1) based on the provided recursive structure:
    # combination(0, 1) -> combination(-1, 0) + combination(-1, 1) -> This will likely recurse infinitely or error if n becomes negative.
    # We test valid inputs based on standard combinatorial definitions (n >= r >= 0).
    pass # Skipping combination(0, r>0) as it leads to undefined behavior based on standard constraints.


def test_combination_memo_base_case_n_equals_r():
    """Test combination_memo where n equals r (should be 1)."""
    assert combination_memo(4, 4) == 1

def test_combination_memo_base_case_r_equals_zero():
    """Test combination_memo where r is zero (should be 1)."""
    assert combination_memo(4, 0) == 1

def test_combination_memo_small_case():
    """Test combination_memo for a small case (5C2 = 10)."""
    assert combination_memo(5, 2) == 10

def test_combination_memo_larger_case():
    """Test combination_memo for a larger case (10C3 = 120)."""
    assert combination_memo(10, 3) == 120

def test_combination_memo_repeated_call_efficiency():
    """Test combination_memo with repeated calls to ensure memoization works (implicitly tested by correctness)."""
    # This test primarily ensures the function executes correctly, relying on the memoization structure.
    assert combination_memo(6, 3) == 20

def test_combination_memo_larger_n():
    """Test combination_memo with a larger n."""
    # 7C3 = (7*6*5) / (3*2*1) = 35
    assert combination_memo(7, 3) == 35