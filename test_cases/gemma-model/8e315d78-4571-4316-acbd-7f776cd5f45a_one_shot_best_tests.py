from __future__ import annotations
import math
import pytest
from source_module import is_prime, compute_nums, solution

def test_is_prime_edge_cases():
    """Tests is_prime function for boundary conditions like 0, 1, 2, 3."""
    assert is_prime(0) is False
    assert is_prime(1) is False
    assert is_prime(2) is True
    assert is_prime(3) is True

def test_is_prime_small_numbers():
    """Tests is_prime for small prime and composite numbers."""
    assert is_prime(4) is False  # Composite
    assert is_prime(9) is False  # Composite (3*3)
    assert is_prime(17) is True # Prime
    assert is_prime(25) is False # Composite (5*5)

def test_is_prime_known_values():
    """Tests is_prime against known values from documentation."""
    assert is_prime(27) is False
    assert is_prime(87) is False
    assert is_prime(563) is True
    assert is_prime(2999) is True
    assert is_prime(67483) is False

def test_is_prime_large_number():
    """Tests is_prime with a larger prime number."""
    # 563 is prime, let's test a slightly larger one if possible, or rely on the implementation logic
    assert is_prime(563) is True

def test_compute_nums_valid_inputs():
    """Tests compute_nums with valid non-negative integer inputs based on documentation."""
    # Test case 1: n=1
    expected_1 = [5777]
    assert compute_nums(1) == expected_1

    # Test case 2: n=2
    expected_2 = [5777, 5993]
    assert compute_nums(2) == expected_2

    # Test case 0: n=0 (Edge case)
    assert compute_nums(0) == []

def test_compute_nums_invalid_input_type():
    """Tests compute_nums raises ValueError for non-integer inputs."""
    with pytest.raises(ValueError, match="n must be an integer"):
        compute_nums("a")

    with pytest.raises(ValueError, match="n must be an integer"):
        compute_nums(1.1)

def test_compute_nums_invalid_input_value():
    """Tests compute_nums raises ValueError for negative inputs."""
    with pytest.raises(ValueError, match="n must be >= 0"):
        compute_nums(-1)

def test_solution_returns_correct_value():
    """Tests the solution function returns the first element of compute_nums(1)."""
    # Based on documentation: compute_nums(1) -> [5777]
    expected_solution = 5777
    assert solution() == expected_solution

# --- New tests from Iteration 2 ---
from __future__ import annotations
import math
import pytest
from unittest.mock import patch
from source_module import *

# FIX: Test the edge case where n=0, which should raise a ValueError based on docstrings.
def test_compute_nums_n_zero():
    """Tests that compute_nums raises ValueError when n is 0."""
    with pytest.raises(ValueError, match="n must be >= 0"):
        compute_nums(0)

# FIX: Test the branch inside compute_nums where the inner while loop completes without finding a prime (the 'else' block).
# This tests the case where num - 2*i*i is never prime for all i such that 2*i*i <= num.
# Since odd_composites is pre-calculated, we need to find an odd composite number that fails the condition.
# We will test the first composite number, 9, to see if it correctly fails the check (though 9 is not in odd_composites, we test the logic flow).
# Since odd_composites starts at 3, the first element is 9 (if 9 is composite, which it is).
# Let's check the logic for the first element of odd_composites, which is 9.
# For num=9:
# i=0: rem = 9 - 0 = 9. is_prime(9) is False. i becomes 1.
# i=1: 2*1*1 <= 9. rem = 9 - 2*1*1 = 7. is_prime(7) is True. Break.
# This path is hard to hit with small numbers. We need a number where all remainders are composite.
# We rely on the known values for compute_nums(1) -> [5777] to ensure the loop structure is tested for success.
# We will test a case that should fail to find a prime remainder, forcing it into the 'else' block.
# Since we cannot easily construct such a number without knowing the full list, we will mock is_prime to force the 'else' block execution.
@patch('source_module.is_prime')
def test_compute_nums_finds_number_in_else_block(mock_is_prime):
    """Tests the path where the inner loop completes without finding a prime remainder, leading to appending to list_nums."""
    # Setup: We need a composite number 'num' such that for all i where 2*i*i <= num, num - 2*i*i is NOT prime.
    # Let's use a known composite number, say 27 (which is in odd_composites).
    # For num=27:
    # i=0: rem = 27. is_prime(27) is False. i=1.
    # i=1: rem = 27 - 2 = 25. is_prime(25) is False. i=2.
    # i=2: rem = 27 - 8 = 19. is_prime(19) is True. Break. (This path is taken)
    
    # To hit the 'else' block, we need all remainders to be composite.
    # We mock is_prime to always return False for the relevant checks.
    mock_is_prime.side_effect = lambda x: False
    
    # We expect compute_nums(1) to return [odd_composites[0]] if the loop structure is correct.
    # odd_composites[0] is 5777.
    result = compute_nums(1)
    
    # Assert that the logic path that appends to list_nums is executed for the first element.
    assert result == [odd_composites[0]]

# FIX: Test the case where compute_nums is called with a non-integer type, ensuring the ValueError is raised.
def test_compute_nums_invalid_input_type():
    """Tests that compute_nums raises ValueError when n is not an integer (e.g., string)."""
    with pytest.raises(ValueError, match="n must be an integer"):
        compute_nums("a")

# FIX: Test the case where compute_nums is called with a float, ensuring the ValueError is raised.
def test_compute_nums_invalid_input_value_float():
    """Tests that compute_nums raises ValueError when n is a float."""
    with pytest.raises(ValueError, match="n must be an integer"):
        compute_nums