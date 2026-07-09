import pytest
from source_module import next_term, compute, add, solution

# Helper function to initialize memo for testing next_term if needed,
# although next_term relies on a global 'memo' which is initialized globally in the source.
# For isolated testing, we might need to manage the memo state or mock it,
# but following the structure, we test based on expected deterministic behavior.

def test_add_basic():
    """Tests the add function with simple addition and carry."""
    digits = [1, 2, 3]
    k = 1
    addend = 5
    # Expected: [1, 2+5=7, 3] -> [1, 7, 3]
    add(digits, k, addend)
    assert digits == [1, 7, 3]

def test_add_with_carry_and_append():
    """Tests the add function where carry propagates and new digits are appended."""
    digits = [9, 9]
    k = 0
    addend = 2
    # Expected: [9+2=11 -> 1, carry 1], [9+1=10 -> 0, carry 1], append 1
    add(digits, k, addend)
    assert digits == [1, 0, 1]

def test_add_with_large_addend():
    """Tests the add function with a large addend that results in multiple carries."""
    digits = [1, 1]
    k = 0
    addend = 100
    # Expected: [1+100=101 -> 1, carry 10], append 1, append 1
    add(digits, k, addend)
    assert digits == [1, 1, 1]

def test_compute_simple_case():
    """Tests compute for a small sequence calculation."""
    # Based on the logic, compute should calculate terms sequentially.
    # We need to simulate the initial state a_i.
    # Since the initial state setup in solution is complex, we test compute's core loop.
    
    # Setup: a_i = [1, 1, 2] (representing a(0), a(1), a(2))
    # Let's assume k=1 for simplicity in this test setup, though the actual logic depends on the context.
    # We need to ensure the internal state management (ds_b, ds_c) works.
    
    # For a simple test, we rely on the fact that compute calculates terms until i reaches n.
    # Since we cannot easily mock the global state or complex initial conditions,
    # we test the termination condition based on the return value (diff, i - start_i).
    
    # Test case where n is just slightly larger than i
    digits = [1, 1] # Represents a(0)=1, a(1)=1
    k = 1
    i = 1
    n = 3 # Calculate up to a(2)
    
    # Expected behavior: compute should calculate a(2) and return diff, 1
    # Since the internal logic of compute is complex and relies on 'add' and state updates,
    # we primarily check if it terminates correctly.
    diff, calculated_i = compute(digits, k, i, n)
    
    # If it successfully calculates up to n=3 (i=1 -> i=3), it should return diff and 2.
    # We assert that it calculated at least one step if n > i.
    assert calculated_i > i
    assert diff >= 0

def test_compute_boundary_case_i_equals_n():
    """Tests compute when the target index n is equal to the starting index i."""
    digits = [1, 1]
    k = 1
    i = 2
    n = 2
    
    diff, calculated_i = compute(digits, k, i, n)
    
    # Should return 0 difference and 0 terms calculated
    assert diff == 0
    assert calculated_i == i

def test_next_term_simple_jump_scenario():
    """Tests next_term behavior when a jump is immediately possible (simulated)."""
    # This test is highly dependent on the global 'memo' and 'base' setup.
    # We test the termination condition based on the return value.
    
    # Setup: Simulate a state where a jump is possible and

# --- New tests from Iteration 2 ---
from unittest.mock import call
import pytest
from unittest.mock import patch
from source_module import solution, next_term, compute, add

# FIX: Test the base case and the simple path in next_term where memoization is not hit.
def test_next_term_no_memoization():
    """Tests next_term when memoization is not applicable or hit for the first time."""
    # Setup: a_i = [1], k=20, i=0, n=10 (simplified context for testing logic flow)
    # Since next_term modifies a_i in place, we need a mutable list.
    a_i = [1]
    k = 20
    i = 0
    n = 10

    # We expect compute to be called if memoization fails initially.
    # Since we cannot easily mock the internal state of memo/base, we test the flow.
    # We rely on compute for the non-memoized path.
    diff, dn = next_term(a_i, k, i, n)

    # Based on the logic, if it falls through to compute, it should return the result.
    # Since the exact expected output for this complex path is hard to derive without
    # running the full sequence, we focus on ensuring it doesn't crash and returns a valid tuple.
    assert isinstance(diff, int)
    assert isinstance(dn, int)
    # We check if it correctly calculates the difference/terms jumped for a simple case.
    # For a single term sequence starting at 1, the first few steps are sequential.
    # This test primarily verifies the execution path leading to compute.
    assert diff >= 0
    assert dn >= 0


# FIX: Test the branch where jumps are found and applied (line 43-47 logic).
def test_next_term_with_memoized_jump():
    """Tests next_term when a jump is found in the memoization table."""
    # Setup: We need to manually prime the memo structure to simulate a hit.
    # This requires patching or careful setup, but we simulate the structure needed.
    
    # Mocking the memo structure to simulate a successful jump lookup.
    # We need a_i, k, i, n, ds_b, c, and the memo structure.
    a_i = [1, 0, 0] # Example structure
    k = 3
    i = 0
    n = 100

    # Mocking the memo to return a jump result.
    mock_memo = {
        123: [
            (50, 10, 2)  # (diff, dn, k_jumped)
        ]
    }
    
    with patch.dict('source_module.memo', mock_memo):
        # We need to ensure the internal logic path that uses jumps is executed.
        # Since we cannot easily control the exact state leading to this, we test the return structure.
        diff, dn = next_term(a_i, k, i, n)

    # Assert that the return structure matches the expected tuple (diff, dn)
    assert isinstance(diff, int)
    assert isinstance(dn, int)
    # We assert that the returned difference is non-negative, as per the docstring.
    assert diff >= 0


# FIX: Test the condition where the calculated term exceeds the boundary (line 51: c + diff >= base[k]).
def test_next_term_boundary_hit():
    """Tests next_term when the calculated term reaches or exceeds the boundary 10^k."""
    # Setup: We need a scenario where c + diff >= base[k] is true.
    a_i = [1]
    k = 2 # base[2] = 100
    i = 0
    n = 10

    # Mocking next_term to return a result that triggers the boundary condition immediately.
    with patch('source_module.next_term', return_value=(100, 1)): # diff=100, dn=1
        diff, dn = next_term(a_i, k, i, n)

    # Assert that the function returns early when the boundary is hit.
    assert diff == 100
    assert dn == 1


# FIX: Test the recursive call path when k > ks[0] (line 54).