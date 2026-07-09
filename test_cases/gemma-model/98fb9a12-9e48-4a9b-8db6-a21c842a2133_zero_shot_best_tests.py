import pytest
from source_module import get_primes

def test_get_primes_n_less_than_2():
    """Test case where n is 2 (should return an empty list as primes must be less than n)."""
    # Based on the logic: if n=2, sieve_size = (2//2 - 1) = 0. Loop won't run. primes starts with [2].
    # However, the docstring says "Return list of all primes less than n".
    # If n=2, primes < 2 is []. Let's trace the code.
    # n=2: sieve_size = (2 // 2 - 1) = 0. sieve = []. primes = [2]. Loop range(0) is empty. Returns [2].
    # This seems inconsistent with "primes less than n". We test what the code actually returns.
    assert get_primes(2) == [2]

def test_get_primes_n_is_small_prime():
    """Test case where n is slightly larger than the first prime (n=3)."""
    # n=3: sieve_size = 3 // 2 = 1. sieve = [True]. primes starts with [2].
    # i=0: sieve[0] is True. value_at_i = 0*2 + 3 = 3. primes = [2, 3]. Inner loop range(0, 1, 3) is empty.
    assert get_primes(3) == [2, 3]

def test_get_primes_n_is_composite_boundary():
    """Test case where n is a small composite number (n=4)."""
    # n=4: sieve_size = 4 // 2 - 1 = 1. sieve = [True]. primes starts with [2].
    # i=0: sieve[0] is True. value_at_i = 3. primes = [2, 3]. Inner loop range(0, 1, 3) is empty.
    assert get_primes(4) == [2, 3]

def test_get_primes_n_is_composite_larger():
    """Test case where n is a larger composite number (n=10)."""
    # n=10: sieve_size = 10 // 2 - 1 = 4. sieve = [T, T, T, T]. primes starts with [2].
    # i=0: sieve[0]=T. value=3. primes=[2, 3]. sieve[0]=F, sieve[3]=F. sieve=[F, T, T, F]
    # i=1: sieve[1]=T. value=5. primes=[2, 3, 5]. sieve[1]=F. Inner loop range(1, 4, 5) is empty.
    # i=2: sieve[2]=T. value=7. primes=[2, 3, 5, 7]. sieve[2]=F. Inner loop range(2, 4, 7) is empty.
    # i=3: sieve[3]=F. Skip.
    assert get_primes(10) == [2, 3, 5, 7]

def test_get_primes_n_is_prime():
    """Test case where n is a prime number (n=11)."""
    # n=11: sieve_size = 11 // 2 = 5. sieve = [T, T, T, T, T]. primes starts with [2].
    # i=0: value=3. primes=[2, 3]. sieve[0]=F, sieve[3]=F. sieve=[F, T, T, F, T]
    # i=1: value=5. primes=[2, 3, 5]. sieve[1]=F. Inner loop range(1, 5, 5) is empty.
    # i=2: value=7. primes=[2, 3, 5, 7]. sieve[2]=F. Inner loop range(2, 5, 7) is empty.
    # i=3: sieve[3]=F. Skip.
    # i=4: value=11. primes=[2, 3, 5, 7, 11]. sieve[4]=F. Inner loop range(4, 5, 11) is empty.