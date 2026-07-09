from __future__ import annotations
import pytest
from source_module import search

def test_search_doctest_example():
    """
    Tests the search function against the provided doctest example.
    """
    grid = [
        [0, 1, 0, 0, 0, 0],
        [0, 1, 0, 0, 0, 0],
        [0, 1, 0, 0, 0, 0],
        [0, 1, 0, 0, 1, 0],
        [0, 0, 0, 0, 1, 0]
    ]
    init = [0, 0]
    goal = [4, 5]
    cost = 1
    
    # Initialize heuristic matrix
    rows = len(grid)
    cols = len(grid[0])
    heuristic = [[0] * cols for _ in range(rows)]
    for i in range(rows):
        for j in range(cols):
            heuristic[i][j] = abs(i - goal[0]) + abs(j - goal[1])
            if grid[i][j] == 1:
                heuristic[i][j] = 99

    expected_path = [
        [0, 0], [1, 0], [2, 0], [3, 0], [4, 0], [4, 1], [4, 2], [4, 3], [3, 3],
        [2, 3], [2, 4], [2, 5], [3, 5], [4, 5]
    ]
    expected_action = [
        [0, 0, 0, 0, 0, 0], 
        [2, 0, 0, 0, 0, 0], 
        [2, 0, 0, 0, 3, 3],
        [2, 0, 0, 0, 0, 2], 
        [2, 3, 3, 3, 0, 2]
    ]

    path, action = search(grid, init, goal, cost, heuristic)
    
    assert path == expected_path
    assert action == expected_action

def test_search_start_equals_goal():
    """
    Tests the case where the initial position is already the goal position.
    """
    grid = [[0]]
    init = [0, 0]
    goal = [0, 0]
    cost = 1
    heuristic = [[0]]

    path, action = search(grid, init, goal, cost, heuristic)
    
    # If start == goal, the loop condition might immediately find it, 
    # or the path construction handles it.
    # Based on the logic, if init == goal, the path should likely be [[0, 0]]
    assert path == [[0, 0]]
    # Action should be empty or minimal, depending on implementation details when found immediately
    # Since the loop starts by checking cell, and cell is initialized with start, 
    # if start == goal, it should find it immediately.
    assert action == [[0]] # Action grid size is 1x1, action[0][0] is 0 (no move needed)

def test_search_no_path_possible_blocked_by_wall():
    """
    Tests a scenario where the goal is completely surrounded by obstacles (1s).
    This should raise a ValueError as per the code logic: raise ValueError("Algorithm is unable to find solution")
    """
    grid = [
        [0, 1, 0],
        [1, 1, 1],
        [0, 1, 0]
    ]
    init = [0, 0]
    goal = [2, 0]
    cost = 1
    
    rows = len(grid)
    cols = len(grid[0])
    heuristic = [[0] * cols for _ in range(rows)]
    for i in range(rows):
        for j in range(cols):
            heuristic[i][j] = abs(i - goal[0]) + abs(j - goal[1])
            if grid[i][j] == 1:
                heuristic[i][j] = 99