from operator import attrgetter
from dataclasses import dataclass
import pytest
from source_module import max_tasks

def test_max_tasks_example_one():
    """Test case based on the first example provided in the docstring."""
    tasks_info = [(4, 20), (1, 10), (1, 40), (1, 30)]
    # Expected result: [2, 0]
    assert max_tasks(tasks_info) == [2, 0]

def test_max_tasks_example_two():
    """Test case based on the second example provided in the docstring."""
    tasks_info = [(1, 10), (2, 20), (3, 30), (2, 40)]
    # Expected result: [3, 2]
    assert max_tasks(tasks_info) == [3, 2]

def test_max_tasks_single_task():
    """Test case with a single task."""
    tasks_info = [(9, 10)]
    # Expected result: [0] (Task ID 0 has deadline 9 >= time 1)
    assert max_tasks(tasks_info) == [0]

def test_max_tasks_negative_deadline():
    """Test case where deadlines are negative, expecting an empty result."""
    tasks_info = [(-9, 10)]
    # Expected result: []
    assert max_tasks(tasks_info) == []

def test_max_tasks_empty_list():
    """Test case with an empty input list."""
    tasks_info = []
    # Expected result: []
    assert max_tasks(tasks_info) == []

def test_max_tasks_zero_deadline_tasks():
    """Test case where all tasks have a deadline of 0, expecting an empty result."""
    tasks_info = [(0, 10), (0, 20), (0, 30), (0, 40)]
    # Expected result: [] (Since the first task requires time 1, and deadline 0 < 1)
    assert max_tasks(tasks_info) == []

def test_max_tasks_negative_task_ids_and_deadlines():
    """Test case with negative task IDs and negative deadlines, expecting an empty result."""
    tasks_info = [(-1, 10), (-2, 20), (-3, 30), (-4, 40)]
    # Expected result: [] (Since the first task requires time 1, and deadline is negative)
    assert max_tasks(tasks_info) == []

def test_max_tasks_mixed_deadlines_and_rewards():
    """Test case with mixed deadlines and rewards to ensure sorting by reward works correctly."""
    # Task 0: (Deadline 2, Reward 100)
    # Task 1: (Deadline 1, Reward 10)
    # Task 2: (Deadline 2, Reward 50)
    tasks_info = [(2, 100), (1, 10), (2, 50)]
    # Sorted by reward (desc): Task 0 (100), Task 2 (50), Task 1 (10)
    # Schedule:
    # Time 1: Task 0 (Deadline 2 >= 1) -> Keep ID 0
    # Time 2: Task 2 (Deadline 2 >= 2) -> Keep ID 2
    # Time 3: Task 1 (Deadline 1 < 3) -> Discard
    # Expected result: [0, 2]
    assert max_tasks(tasks_info) == [0, 2]

def test_max_tasks_all_tasks_feasible():
    """Test case where all tasks can be completed."""
    tasks_info = [(1, 10), (2, 20), (3, 30)]
    # Task 0 (D=1 >= 1), Task 1 (D=2 >= 2), Task 2 (D=3 >= 3)
    # Expected result: [0, 1, 2] (Order depends on reward sorting)
    # Rewards: T2(30), T1(20), T0(10) -> IDs: [2, 1, 0]
    assert max_tasks(tasks_info) == [2, 1, 0]

# --- New tests from Iteration 2 ---
from operator import attrgetter
from dataclasses import dataclass
import pytest
from unittest.mock import patch
from source_module import max_tasks

def test_max_tasks_doc_example_one():
    """Test case based on the first doctest example: [(4, 20), (1, 10), (1, 40), (1, 30)] -> [2, 0]"""
    tasks_info = [(4, 20), (1, 10), (1, 40), (1, 30)]
    # Task IDs: 0:(4, 20), 1:(1, 10), 2:(1, 40), 3:(1, 30)
    # Sorted by reward (desc): Task 2 (40), Task 0 (20), Task 3 (30) -> Wait, 30 > 20.
    # Correct sort order by reward: Task 2 (40), Task 3 (30), Task 0 (20), Task 1 (10)
    # Task 2 (d=1, r=40): deadline 1 >= 1 (Keep) -> Index 1 (Task ID 2)
    # Task 3 (d=1, r=30): deadline 1 >= 2 (False)
    # Task 0 (d=4, r=20): deadline 4 >= 3 (Keep) -> Index 3 (Task ID 0)
    # Task 1 (d=1, r=10): deadline 1 >= 4 (False)
    # Expected result based on logic: [2, 0]
    assert max_tasks(tasks_info) == [2, 0]

def test_max_tasks_doc_example_two():
    """Test case based on the second doctest example: [(1, 10), (2, 20), (3, 30), (2, 40)] -> [3, 2]"""
    tasks_info = [(1, 10), (2, 20), (3, 30), (2, 40)]
    # Task IDs: 0:(1, 10), 1:(2, 20), 2:(3, 30), 3:(2, 40)
    # Sorted by reward (desc): Task 3 (40), Task 2 (30), Task 1 (20), Task 0 (10)
    # Task 3 (d=2, r=40): deadline 2 >= 1 (Keep) -> Index 1 (Task ID 3)
    # Task 2 (d=3, r=30): deadline 3 >= 2 (Keep) -> Index 2 (Task ID 2)
    # Task 1 (d=2, r=20): deadline 2 >= 3 (False)
    # Task 0 (d=1, r=10): deadline 1 >= 4 (False)
    # Expected result based on logic: [3, 2]
    assert max_tasks(tasks_info) == [3, 2]

def test_max_tasks_single_task():
    """Test case based on the third doctest example: [(9, 10)] -> [0]"""
    tasks_info = [(9, 10)]
    # Task ID 0: (d=9, r=10)
    # Sorted: Task 0.
    # Task 0 (d=9, r=10): deadline 9 >= 1 (Keep) -> Index 1 (Task ID 0)
    assert max_tasks(tasks_info) == [0]

def test_max_tasks_negative_deadline():
    """Test case based on the fourth doctest example: [(-9, 10)] -> []"""
    tasks_info = [(-9, 10)]
    # Task ID 0: (d=-9, r=10)
    # Sorted: Task 0.
    # Task 0 (d=-9, r=10): deadline -9 >= 1 (False)
    assert max_tasks(tasks_info) == []

def test_max_tasks_empty_list():
    """Test case based on the fifth doctest example: [] -> []"""
    tasks_info = []
    assert max_tasks(tasks_info) == []