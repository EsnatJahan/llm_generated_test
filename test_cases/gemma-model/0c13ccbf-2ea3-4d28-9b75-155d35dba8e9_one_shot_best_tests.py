import pytest
from source_module import is_pentagonal, solution

def test_is_pentagonal_known_true_cases():
    """Tests is_pentagonal with known true values from documentation."""
    assert is_pentagonal(330) is True
    assert is_pentagonal(2380) is True

def test_is_pentagonal_known_false_cases():
    """Tests is_pentagonal with known false values from documentation."""
    assert is_pentagonal(7683) is False

def test_is_pentagonal_small_numbers():
    """Tests is_pentagonal with small numbers, including P1=1."""
    # P1 = 1 (i=1): 1*(3*1-1)/2 = 1
    assert is_pentagonal(1) is True
    # P2 = 5 (i=2): 2*(3*2-1)/2 = 5
    assert is_pentagonal(5) is True
    # Not pentagonal
    assert is_pentagonal(2) is False
    assert is_pentagonal(4) is False

def test_is_pentagonal_boundary_conditions():
    """Tests is_pentagonal near boundaries or non-pentagonal values."""
    # Test a value slightly larger than a known pentagonal number
    # P10 = 145. P11 = 145 + 14*(3*11-1)/2 = 145 + 14*32/2 = 145 + 224 = 369
    assert is_pentagonal(145) is True
    assert is_pentagonal(369) is True
    assert is_pentagonal(368) is False

def test_solution_known_correct_value():
    """Tests solution with the known correct result for limit=5000."""
    expected_result = 5482660
    assert solution(5000) == expected_result

def test_solution_small_limit():
    """Tests solution with a very small limit where no pair might be found."""
    # Since the problem implies finding a pair, a small limit might return -1 if no pair exists within the generated set.
    # We test a limit where the set of pentagonal numbers is small.
    # Pentagonal numbers up to limit=10: [1, 5, 12]
    # P1=1, P2=5: Sum=6 (not pentagonal), Diff=4 (not pentagonal)
    # P1=1, P2=12: Sum=13 (not pentagonal), Diff=11 (not pentagonal)
    # P1=5, P2=12: Sum=17 (not pentagonal), Diff=7 (not pentagonal)
    assert solution(10) == -1

def test_solution_limit_just_above_first_pair():
    """Tests solution with a limit large enough to potentially find the smallest pair."""
    # Based on the problem description, the smallest pair yielding a result is sought.
    # We test a limit slightly larger than the first few pentagonal numbers to ensure the loop runs.
    # Since the known answer for 5000 is large, we expect a large result here too, or -1 if the pair isn't found.
    # We rely on the implementation logic for this test.
    assert solution(100) != -1