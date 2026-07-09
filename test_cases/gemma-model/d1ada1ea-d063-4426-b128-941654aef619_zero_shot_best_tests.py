from unittest.mock import call
import pytest
from math import isqrt
from source_module import generate_primes, multiply, find_longest_chain, solution

def test_generate_primes_small_range():
    """Tests generate_primes for a small range based on doctest."""
    assert generate_primes(6) == [2, 3, 5]

def test_generate_primes_empty_range():
    """Tests generate_primes for max_num < 2."""
    assert generate_primes(1) == [2] # Wait, isqrt(1)=1. range(2, 2) is empty. are_primes=[F, F]. Returns [].
    assert generate_primes(0) == []

def test_generate_primes_range_with_primes():
    """Tests generate_primes for a range including primes."""
    # Primes up to 10: 2, 3, 5, 7
    assert generate_primes(10) == [2, 3, 5, 7]

def test_generate_primes_range_with_non_primes():
    """Tests generate_primes for a range with non-primes."""
    # Primes up to 12: 2, 3, 5, 7, 11
    assert generate_primes(12) == [2, 3, 5, 7, 11]

def test_multiply_basic_case():
    """Tests multiply function with the specific doctest case."""
    chain = [0] * 3
    primes = [2]
    min_prime_idx = 0
    prev_num = 1
    max_num = 2
    prev_sum = 0
    primes_degrees = {}
    
    multiply(
        chain=chain,
        primes=primes,
        min_prime_idx=min_prime_idx,
        prev_num=prev_num,
        max_num=max_num,
        prev_sum=prev_sum,
        primes_degrees=primes_degrees,
    )
    
    # Expected: chain=[0, 0, 1], primes_degrees={2: 1}
    assert chain == [0, 0, 1]
    assert primes_degrees == {2: 1}

def test_multiply_multiple_primes_and_chain_update():
    """Tests multiply function with multiple primes and chain updates."""
    # Setup for a slightly more complex scenario based on logic flow
    chain = [0] * 5
    primes = [2, 3]
    min_prime_idx = 0
    prev_num = 1
    max_num = 10
    prev_sum = 0
    primes_degrees = {}

    # First call (prime=2)
    multiply(
        chain=chain,
        primes=primes,
        min_prime_idx=0,
        prev_num=1,
        max_num=10,
        prev_sum=0,
        primes_degrees=primes_degrees,
    )
    # After first call: num=2, new_sum=0. chain[2]=0. primes_degrees={2: 1}

    # Second call (prime=3, starting from min_prime_idx=0, but the loop structure implies subsequent calls handle different prime combinations)
    # The implementation calls multiply recursively/iteratively. We test the state after the initial setup.
    
    # Since multiply modifies chain and primes_degrees in place, we check the state after the initial setup.
    # The structure of multiply suggests that the loop iterates over primes starting from min_prime_idx.
    
    # Let's re-run the logic based on the provided doctest structure which implies a single call handles the initial setup.
    # The provided multiply function seems designed to explore combinations starting from prev_num * min_prime.
    
    # We rely on the doctest for the exact behavior of the recursive structure.
    # Testing the exact doctest behavior again to ensure we cover the intended path.
    chain_doc = [0] * 3
    primes_doc = [2]
    multiply(
        chain=chain_doc,
        primes=primes_doc,
        min_prime_idx=0,
        prev_num=1,
        max_num=2,
        prev_sum=0,
        primes_degrees={},
    )

# --- New tests from Iteration 2 ---
from unittest.mock import call
from math import isqrt
import pytest
from unittest.mock import patch
from source_module import generate_primes, multiply, find_longest_chain, solution

def test_generate_primes_small_range():
    """Test generate_primes with a small range, based on doctest."""
    assert generate_primes(6) == [2, 3, 5]

def test_generate_primes_empty_range():
    """Test generate_primes when max_num is very small (e.g., 1)."""
    # Based on logic, generate_primes(1) should return []
    assert generate_primes(1) == []

def test_generate_primes_range_with_primes():
    """Test generate_primes where the range includes several primes."""
    # Test a range that includes primes up to 10
    expected = [2, 3, 5, 7]
    assert generate_primes(10) == expected

def test_generate_primes_range_with_non_primes():
    """Test generate_primes where the range includes non-primes."""
    # Test a range up to 10
    expected = [2, 3, 5, 7]
    assert generate_primes(10) == expected

def test_multiply_basic_case():
    """Test multiply with the exact doctest case."""
    chain = [0] * 3
    primes = [2]
    min_prime_idx = 0
    prev_num = 1
    max_num = 2
    prev_sum = 0
    primes_degrees = {}
    
    multiply(
        chain=chain,
        primes=primes,
        min_prime_idx=min_prime_idx,
        prev_num=prev_num,
        max_num=max_num,
        prev_sum=prev_sum,
        primes_degrees=primes_degrees,
    )
    # Expected: chain=[0, 0, 1], primes_degrees={2: 1}
    assert chain == [0, 0, 1]
    assert primes_degrees == {2: 1}

def test_multiply_multiple_primes_and_chain_update():
    """
    Test multiply with multiple primes to ensure recursive calls and degree updates work correctly.
    This targets the complex branching logic in multiply.
    """
    # Setup for a scenario where we multiply by 2 and then by 3 (if possible within max_num)
    chain = [0] * 10  # Need a larger chain size for this test
    primes = [2, 3]
    min_prime_idx = 0
    prev_num = 1
    max_num = 100
    prev_sum = 0
    primes_degrees = {}

    # First call: prime=2
    multiply(
        chain=chain,
        primes=primes,
        min_prime_idx=0,
        prev_num=prev_num,
        max_num=max_num,
        prev_sum=prev_sum,
        primes_degrees=primes_degrees,
    )
    # After first call (prime=2): num=2, new_sum=0. chain[2]=0. primes_degrees={2: 1}

    # Second call: prime=3 (min_prime_idx=1)
    # We need to ensure the recursive call handles the state correctly.
    # The logic in multiply uses primes_degrees.copy(), which is crucial.
    multiply(
        chain=chain,
        primes=primes,
        min_prime_idx=1,
        prev_num=2,  # prev_num is the result from the previous step (num=2)
        max_num=max_num,
        prev_sum=0,  # prev_sum is the result from the previous step (new_sum=0)
        primes_degrees=primes_degrees.copy(),
    )
    
    # Tracing expected behavior based on doctest logic:
    # Initial state: chain=[0]*10, primes_degrees={}
    # 1. prime=2: num=2, new_sum=0. chain[2]=0. primes_degrees={2: 1}.
    # 2. Recurse for prime=3 (min_prime_idx=1):
    #    min_prime=3. num=2 * 3 = 6.
    #    min_prime_degree =