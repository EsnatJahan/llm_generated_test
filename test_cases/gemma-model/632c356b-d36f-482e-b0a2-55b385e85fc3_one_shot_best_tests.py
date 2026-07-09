import pytest
from source_module import climb_stairs, climb_stairs_optimized

def test_climb_stairs_base_case_one_step():
    """Test climbing 1 step."""
    # Ways to climb 1 step: [1] -> 1 way
    assert climb_stairs(1) == 1
    assert climb_stairs_optimized(1) == 1

def test_climb_stairs_two_steps():
    """Test climbing 2 steps."""
    # Ways to climb 2 steps: [1, 1], [2] -> 2 ways
    assert climb_stairs(2) == 2
    assert climb_stairs_optimized(2) == 2

def test_climb_stairs_three_steps():
    """Test climbing 3 steps."""
    # Ways to climb 3 steps: [1, 1, 1], [1, 2], [2, 1] -> 3 ways
    assert climb_stairs(3) == 3
    assert climb_stairs_optimized(3) == 3

def test_climb_stairs_four_steps():
    """Test climbing 4 steps."""
    # Ways to climb 4 steps: [1, 1, 1, 1], [1, 1, 2], [1, 2, 1], [2, 1, 1], [2, 2] -> 5 ways
    assert climb_stairs(4) == 5
    assert climb_stairs_optimized(4) == 5

def test_climb_stairs_five_steps():
    """Test climbing 5 steps."""
    # Ways to climb 5 steps: 8 ways
    assert climb_stairs(5) == 8
    assert climb_stairs_optimized(5) == 8

def test_climb_stairs_larger_number():
    """Test climbing a larger number of steps (e.g., 10 steps)."""
    # Fibonacci sequence: F(n+1) where F(1)=1, F(2)=1.
    # Steps: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10
    # Ways: 1, 2, 3, 5, 8, 13, 21, 34, 55, 89
    assert climb_stairs(10) == 89
    assert climb_stairs_optimized(10) == 89

def test_climb_stairs_edge_case_zero_steps():
    """Test the edge case where steps is 0 (though docstring implies positive integer)."""
    # Based on implementation: steps=0 -> loop range(1, 0) is empty. arr=[1, 1]. Returns arr[-1] which is 1.
    # If 0 steps means 1 way (do nothing), the implementation yields 1.
    assert climb_stairs(0) == 1
    assert climb_stairs_optimized(0) == 1

def test_climb_stairs_negative_input_behavior():
    """Test behavior with negative input, although the docstring specifies positive integer."""
    # If steps is negative, range(1, negative) is empty. arr=[1, 1]. Returns 1.
    assert climb_stairs(-5) == 1
    assert climb_stairs_optimized(-5) == 1