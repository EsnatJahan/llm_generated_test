import pytest
from source_module import next_term, compute, add, solution

# Helper function to initialize memoization structure for testing next_term
# Since memo is global, we need to clear it or manage it per test if necessary,
# but for simplicity in this context, we rely on the function's internal state management
# or ensure tests are isolated.

@pytest.fixture(autouse=True)
def setup_memo():
    """Fixture to clear the global memoization dictionary before each test."""
    # Accessing the global variable directly to clear it for isolation
    global memo
    memo = {}

def test_add_basic_addition():
    """Tests the add function with simple addition and carry operations."""
    digits = [1, 2, 3, 4]
    k = 2
    addend = 5
    # Expected: [1, 2, 3+5=8, 4] -> [1, 2, 8, 4] (if we trace carefully)
    # Trace:
    # j=2: s = 3 + 5 = 8. digits[2] = 8. addend = 5 // 10 + 0 = 0.
    # Break.
    expected_digits = [1, 2, 8, 4]
    add(digits, k, addend)
    assert digits == expected_digits

def test_add_with_carry_and_append():
    """Tests the add function where carry propagates and new digits are appended."""
    digits = [9, 9]
    k = 1
    addend = 5
    # Trace:
    # j=1: s = 9 + 5 = 14. digits[1] = 4. addend = 5 // 10 + 1 = 1.
    # Loop ends.
    # while addend > 0:
    #   addend=1, digit=1. digits.append(1). addend=0.
    expected_digits = [9, 4, 1]
    add(digits, k, addend)
    assert digits == expected_digits

def test_add_no_change():
    """Tests add function when addend is 0."""
    digits = [1, 2, 3]
    k = 1
    addend = 0
    add(digits, k, addend)
    assert digits == [1, 2, 3]

def test_add_with_large_addend():
    """Tests add function with a large addend that causes multiple carries."""
    digits = [1, 1]
    k = 0
    addend = 15
    # Trace:
    # j=0: s = 1 + 15 = 16. digits[0] = 6. addend = 15 // 10 + 1 = 2.
    # j=1: s = 1 + 2 = 3. digits[1] = 3. addend = 2 // 10 + 0 = 0.
    # Break.
    expected_digits = [6, 3]
    add(digits, k, addend)
    assert digits == expected_digits

def test_compute_simple_sequence():
    """Tests compute function for a small sequence calculation."""
    # Based on the sequence definition: a(0)=1, a(1)=1, a(2)=2, a(3)=4, a(4)=8, ...
    # The sequence definition in the problem description is:
    # a(0) = 1
    # a(n) is the sum of the digits of all preceding terms.
    # a(1) = sum(a(0)) = sum(1) = 1
    # a(2) = sum(a(0), a(1)) = 1 + 1 = 2
    # a(3) = sum(a(0), a(1), a(2)) = 1 + 1 + 2 = 4
    # a(4) = 1 + 1 + 2 + 4 = 8
    # a(5) = 1 + 1 + 2 + 4 + 8 = 16
    
    # We test compute(a_i, k, i, n) which seems to calculate terms sequentially.
    # Let's test compute(a_i=[1], k=

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import solution, next_term, compute, add

# FIX: Test the base case a(0) = 1 and the initial sequence generation logic implicitly handled by solution.
def test_solution_base_case_n_equals_1():
    """Test the solution for n=1, which should be a(1) = sum of digits of a(0)=1, which is 1."""
    # Tracing: solution starts with digits=[1], i=1, dn=0.
    # next_term is called. If n=1, max_dn = 1 - 1 = 0.
    # The loop condition `if dn == n - i:` (0 == 1 - 1) breaks immediately.
    # a_n = 1 * 10^0 = 1.
    assert solution(1) == 1

# FIX: Test the known value solution(10) = 62, ensuring the logic path is correct.
def test_solution_known_value_10():
    """Test the known value solution(10) = 62."""
    assert solution(10) == 62

# FIX: Test the known value solution(10**6) = 31054319.
def test_solution_known_value_10_to_the_6():
    """Test the known value solution(10**6) = 31054319."""
    assert solution(10**6) == 31054319

# FIX: Test the known value solution(10**15) = 73597483551591773.
def test_solution_known_value_10_to_the_15():
    """Test the known value solution(10**15) = 73597483551591773."""
    assert solution(10**15) == 73597483551591773

# FIX: Test the behavior of add function when carry propagates multiple times and appends new digits.
def test_add_with_large_addend():
    """Test the add function when the addend causes multiple carries and appends new digits."""
    digits = [1, 9]  # Represents 19
    k = 0
    addend = 12
    # Expected: 19 + 12 = 31. digits should become [3, 1]
    # Trace:
    # j=0: s = 1 + 12 = 13. q=1, digits[0]=3. addend = 12//10 + 1 = 2.
    # j=1: s = 9 + 2 = 11. q=1, digits[1]=1. addend = 2//10 + 1 = 1.
    # addend > 0: addend=1. digits.append(1). digits=[3, 1, 1] (Wait, the logic seems to handle the carry propagation differently)
    
    # Re-tracing add based on source code:
    # digits=[1, 9], k=0, addend=12
    # j=0: s=1+12=13. q=1, digits[0]=3. addend = 1 + 1 = 2.
    # j=1: s=9+2=11. q=1, digits[1]=1. addend = 0 + 1 = 1.
    # addend=1 > 0. digits.append(1). digits=[3, 1, 1]
    
    # Let's test a simpler case where it should stop early if addend becomes 0.
    digits_simple = [1, 2] # 12
    addend_simple = 5
    # Expected: 12 + 5 = 17. digits should become [1, 7]
    # Trace:
    # j=0: s=1+5=6. digits[0]=6. addend = 5//10 = 0.
    # addend=0. break.
    # Result: digits=[6, 2]. Wait, the logic for updating addend when s < 10 is: addend = addend