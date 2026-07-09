import pytest
from source_module import climb_stairs, climb_stairs_optimized

def test_climb_stairs_base_case_one():
    """Test the climb_stairs function for the base case of 1 step."""
    # steps = 1. Expected ways: 1 (1 step)
    assert climb_stairs(1) == 1

def test_climb_stairs_base_case_two():
    """Test the climb_stairs function for the base case of 2 steps."""
    # steps = 2. Expected ways: 2 (1+1, 2)
    assert climb_stairs(2) == 2

def test_climb_stairs_small_case_three():
    """Test the climb_stairs function for steps = 3."""
    # steps = 3. Expected ways: 3 (1+1+1, 1+2, 2+1)
    assert climb_stairs(3) == 3

def test_climb_stairs_case_four():
    """Test the climb_stairs function for steps = 4."""
    # steps = 4. Expected ways: 5 (1+1+1+1, 1+1+2, 1+2+1, 2+1+1, 2+2)
    assert climb_stairs(4) == 5

def test_climb_stairs_case_five():
    """Test the climb_stairs function for steps = 5."""
    # steps = 5. Expected ways: 8
    assert climb_stairs(5) == 8

def test_climb_stairs_larger_case_ten():
    """Test the climb_stairs function for a larger input (steps = 10)."""
    # Fibonacci sequence: F(n+1) where F(1)=1, F(2)=1.
    # Ways for steps=10 should be F(11) = 89
    assert climb_stairs(10) == 89

def test_climb_stairs_edge_case_positive_integer_one():
    """Test climb_stairs with the smallest positive integer input (1)."""
    assert climb_stairs(1) == 1

def test_climb_stairs_edge_case_positive_integer_two():
    """Test climb_stairs with the smallest input requiring two steps (2)."""
    assert climb_stairs(2) == 2

def test_climb_stairs_optimized_base_case_one():
    """Test the climb_stairs_optimized function for steps = 1."""
    # a_steps starts at 1, b_steps starts at 1. Loop runs once.
    # Iter 1: a_steps=1, b_steps=1+1=2. Returns a_steps (which is 1).
    assert climb_stairs_optimized(1) == 1

def test_climb_stairs_optimized_base_case_two():
    """Test the climb_stairs_optimized function for steps = 2."""
    # a_steps starts at 1, b_steps starts at 1. Loop runs twice.
    # Iter 1: a_steps=1, b_steps=2.
    # Iter 2: a_steps=2, b_steps=3. Returns a_steps (which is 2).
    assert climb_stairs_optimized(2) == 2

def test_climb_stairs_optimized_case_three():
    """Test the climb_stairs_optimized function for steps = 3."""
    # Iter 1: a_steps=1, b_steps=2.
    # Iter 2: a_steps=2, b_steps=3.
    # Iter 3: a_steps=3, b_steps=5. Returns a_steps (which is 3).
    assert climb_stairs_optimized(3) == 3

def test_climb_stairs_optimized_larger_case_ten():
    """Test the climb_stairs_optimized function for steps = 10."""
    # This should yield the 11th Fibonacci number (F_11 = 89)
    assert climb_stairs_optimized(10) == 89

def test_climb_stairs_optimized_edge_case_one():
    """Test climb_stairs_optimized with input 1."""
    assert climb_stairs_optimized(1) == 1