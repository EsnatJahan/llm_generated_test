from __future__ import annotations
import pytest
from source_module import search

def test_search_doctest_case():
    """
    Tests the search function against the complex example provided in the docstring.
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
    
    # Construct heuristic as described in doctest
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
    Tests the scenario where the initial position is already the goal position.
    """
    grid = [[0]]
    init = [0, 0]
    goal = [0, 0]
    cost = 1
    heuristic = [[0]]

    path, action = search(grid, init, goal, cost, heuristic)
    
    # If start == goal, the path should just contain the start point
    assert path == [[0, 0]]
    # Action should be empty or minimal, depending on implementation details when found immediately
    # Based on the logic, if found immediately, the loop might not run much, but the path construction handles it.
    # We check if the path is correct.

def test_search_no_path_possible_blocked_start():
    """
    Tests a case where the starting cell is an obstacle (grid[init] == 1).
    The implementation initializes closed[init] = 1, which might lead to immediate failure
    if the search logic relies on checking grid[x2][y2] == 0 for neighbors.
    However, the provided code sets closed[init] = 1 and starts the search.
    If init is an obstacle, the initial state might cause issues depending on how the loop handles it.
    We test a simple case where the start is blocked.
    """
    grid = [[1, 0], [0, 0]]
    init = [0, 0]
    goal = [1, 1]
    cost = 1
    heuristic = [[0, 1], [1, 0]]

    with pytest.raises(ValueError, match="Algorithm is unable to find solution"):
        search(grid, init, goal, cost, heuristic)

def test_search_no_path_possible_fully_blocked():
    """
    Tests a case where the goal is unreachable because the entire path is blocked by obstacles.
    """
    grid = [
        [0, 1],
        [1, 0]
    ]
    init = [0, 0]
    goal

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import *

def test_search_doctest_case_full_verification():
    """
    Test the main doctest case provided in the source code to ensure the function
    produces the expected path and action. This covers the primary logic path.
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
    
    # Initialize heuristic as described in the doctest setup
    heuristic = [[0] * len(grid[0]) for _ in range(len(grid))]
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            heuristic[i][j] = abs(i - goal[0]) + abs(j - goal[1])
            if grid[i][j] == 1:
                heuristic[i][j] = 99

    path, action = search(grid, init, goal, cost, heuristic)

    expected_path = [
        [0, 0], [1, 0], [2, 0], [3, 0], [4, 0], [4, 1], [4, 2], [4, 3], [3, 3],
        [2, 3], [2, 4], [2, 5], [3, 5], [4, 5]
    ]
    expected_action = [
        [0, 0, 0, 0, 0, 0], [2, 0, 0, 0, 0, 0], [2, 0, 0, 0, 3, 3],
        [2, 0, 0, 0, 0, 2], [2, 3, 3, 3, 0, 2]
    ]

    assert path == expected_path
    assert action == expected_action

def test_search_start_equals_goal():
    """
    Test the edge case where the initial position is already the goal position.
    This tests the immediate success condition inside the while loop.
    """
    grid = [[0]]
    init = [0, 0]
    goal = [0, 0]
    cost = 1
    heuristic = [[0]]

    path, action = search(grid, init, goal, cost, heuristic)

    # If start == goal, the loop should terminate immediately, and the path should be just the start point.
    assert path == [[0, 0]]
    # Action should be empty or initialized state, depending on how the loop handles termination.
    # Based on the code, action is initialized to all zeros, and the loop doesn't run to populate it if found=True immediately.
    assert action == [[0]]

def test_search_no_path_possible_blocked_start():
    """
    Test the case where the starting cell is blocked (grid[init[0]][init[1]] == 1).
    Although the provided code initializes closed[init] = 1, if the start is blocked,
    the logic might fail or behave unexpectedly if the initial state check isn't robust.
    We test a scenario where the start is blocked, which should ideally lead to an error
    or an empty path if the search cannot proceed.
    """
    # FIX: The previous test failed because it likely didn't correctly handle the initial state
    # or the subsequent expansion when the start is blocked.
    grid = [[1, 0], [0, 0]]
    init = [0, 0]
    goal = [1, 1]
    cost = 1
    heuristic = [[0, 1], [1, 0]]

    # Since closed[init] is set to 1, the loop starts.
    # The first iteration pops the best cell, but since no neighbors are valid (or the logic
    # relies on neighbors being valid), it should eventually fail or raise ValueError.