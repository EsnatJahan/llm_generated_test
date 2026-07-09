import pytest
from source_module import josephus_recursive, find_winner, josephus_iterative

def test_josephus_recursive_base_case_one():
    """Test josephus_recursive for the base case where num_people is 1."""
    assert josephus_recursive(1, 5) == 0

def test_josephus_recursive_known_case_7_3():
    """Test josephus_recursive with known values (7, 3)."""
    # Based on doctest: josephus_recursive(7, 3) == 3 (0-indexed result)
    assert josephus_recursive(7, 3) == 3

def test_josephus_recursive_known_case_10_2():
    """Test josephus_recursive with known values (10, 2)."""
    # Based on doctest: josephus_recursive(10, 2) == 4 (0-indexed result)
    assert josephus_recursive(10, 2) == 4

def test_josephus_recursive_invalid_input_non_positive_num_people():
    """Test josephus_recursive raises ValueError for non-positive num_people."""
    with pytest.raises(ValueError, match="num_people or step_size is not a positive integer."):
        josephus_recursive(0, 2)
    with pytest.raises(ValueError, match="num_people or step_size is not a positive integer."):
        josephus_recursive(-5, 2)

def test_josephus_recursive_invalid_input_non_positive_step_size():
    """Test josephus_recursive raises ValueError for non-positive step_size."""
    with pytest.raises(ValueError, match="num_people or step_size is not a positive integer."):
        josephus_recursive(7, 0)
    with pytest.raises(ValueError, match="num_people or step_size is not a positive integer."):
        josephus_recursive(7, -2)

def test_josephus_recursive_invalid_input_wrong_type():
    """Test josephus_recursive raises ValueError for non-integer inputs."""
    with pytest.raises(ValueError, match="num_people or step_size is not a positive integer."):
        josephus_recursive(1.9, 2)
    with pytest.raises(ValueError, match="num_people or step_size is not a positive integer."):
        josephus_recursive("cat", 2)

def test_find_winner_known_case_7_3():
    """Test find_winner with known values (7, 3)."""
    # Based on doctest: find_winner(7, 3) == 4 (1-based index)
    assert find_winner(7, 3) == 4

def test_find_winner_known_case_10_2():
    """Test find_winner with known values (10, 2)."""
    # Based on doctest: find_winner(10, 2) == 5 (1-based index)
    assert find_winner(10, 2) == 5

def test_find_winner_edge_case_two_people():
    """Test find_winner for a simple case (2 people, step_size 1)."""
    # People: [1, 2]. Start at 1. Eliminate 1. Winner is 2.
    # josephus_recursive(2, 1) = (josephus_recursive(1, 1) + 1) % 2 = (0 + 1) % 2 = 1. Winner = 1 + 1 = 2.
    assert find_winner(2, 1) == 2

def test_find_winner_edge_case_two_people_step_two():
    """Test find_winner for two people, step_size 2."""
    # People: [1, 2]. Start at 1. Skip 1 (eliminate 2). Winner is 1.
    # josephus_recursive(2, 2) = (josephus_recursive(1, 2) + 2) % 2 = (0 + 2) % 2 = 0. Winner = 0 + 1 = 1.
    assert find_winner(2, 2) == 1