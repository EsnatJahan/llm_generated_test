import pytest
from source_module import josephus_recursive, find_winner, josephus_iterative

def test_josephus_recursive_known_values():
    """Test josephus_recursive against known correct values from documentation."""
    # josephus_recursive(7, 3) -> 3 (0-based index)
    assert josephus_recursive(7, 3) == 3
    # josephus_recursive(10, 2) -> 4 (0-based index)
    assert josephus_recursive(10, 2) == 4

def test_josephus_recursive_base_case():
    """Test the base case where num_people is 1."""
    assert josephus_recursive(1, 5) == 0

def test_josephus_recursive_invalid_input_type():
    """Test that ValueError is raised if num_people is not an integer."""
    with pytest.raises(ValueError, match="num_people or step_size is not a positive integer."):
        josephus_recursive(1.9, 2)

def test_josephus_recursive_invalid_input_value():
    """Test that ValueError is raised if num_people is zero or negative."""
    with pytest.raises(ValueError, match="num_people or step_size is not a positive integer."):
        josephus_recursive(0, 2)
    with pytest.raises(ValueError, match="num_people or step_size is not a positive integer."):
        josephus_recursive(-2, 2)

def test_josephus_recursive_invalid_step_size():
    """Test that ValueError is raised if step_size is zero or negative."""
    with pytest.raises(ValueError, match="num_people or step_size is not a positive integer."):
        josephus_recursive(7, 0)
    with pytest.raises(ValueError, match="num_people or step_size is not a positive integer."):
        josephus_recursive(7, -2)

def test_find_winner_known_values():
    """Test find_winner against known correct values from documentation."""
    # find_winner(7, 3) -> 4 (1-based index)
    assert find_winner(7, 3) == 4
    # find_winner(10, 2) -> 5 (1-based index)
    assert find_winner(10, 2) == 5

def test_josephus_iterative_known_values():
    """Test josephus_iterative against known correct values from documentation."""
    # josephus_iterative(5, 2) -> 3
    assert josephus_iterative(5, 2) == 3
    # josephus_iterative(7, 3) -> 4
    assert josephus_iterative(7, 3) == 4

def test_josephus_iterative_simple_case():
    """Test iterative solution for a small, simple case (N=3, K=2)."""
    # Circle: [1, 2, 3]. Start at 1. Eliminate 2. Circle: [1, 3]. Start at 3. Eliminate 1. Winner: 3.
    # josephus_iterative(3, 2) -> [1, 2, 3] -> current=(0+2-1)%3 = 1. pop(1) -> [1, 3]. current=(1+2-1)%2 = 0. pop(0) -> [3]. Winner: 3.
    assert josephus_iterative(3, 2) == 3

def test_josephus_iterative_case_n_equals_1():
    """Test iterative solution when num_people is 1."""
    assert josephus_iterative(1, 5) == 1

def test_josephus_iterative_case_step_size_equals_one():
    """Test iterative solution when step_size is 1 (should return the last person in the list, which is N)."""
    # If step_size is 1, the person at index (current + 1 - 1) % len(circle) is eliminated.
    # The last person remaining should be N.
    assert josephus_iterative(5, 1) == 5