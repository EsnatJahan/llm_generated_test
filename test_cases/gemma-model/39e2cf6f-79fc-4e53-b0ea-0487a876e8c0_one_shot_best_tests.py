from operator import attrgetter
from dataclasses import dataclass
import pytest
from source_module import max_tasks

def test_max_tasks_example_1():
    """Tests the first example provided in the docstring."""
    tasks_info = [(4, 20), (1, 10), (1, 40), (1, 30)]
    # Expected result based on documentation: [2, 0]
    assert max_tasks(tasks_info) == [2, 0]

def test_max_tasks_example_2():
    """Tests the second example provided in the docstring."""
    tasks_info = [(1, 10), (2, 20), (3, 30), (2, 40)]
    # Expected result based on documentation: [3, 2]
    assert max_tasks(tasks_info) == [3, 2]

def test_max_tasks_single_task():
    """Tests the case with a single task."""
    tasks_info = [(9, 10)]
    # Expected result based on documentation: [0]
    assert max_tasks(tasks_info) == [0]

def test_max_tasks_negative_deadline():
    """Tests the case where all deadlines are negative."""
    tasks_info = [(-9, 10)]
    # Expected result based on documentation: []
    assert max_tasks(tasks_info) == []

def test_max_tasks_empty_list():
    """Tests the edge case of an empty input list."""
    tasks_info = []
    # Expected result based on documentation: []
    assert max_tasks(tasks_info) == []

def test_max_tasks_zero_deadline():
    """Tests tasks with zero deadlines."""
    tasks_info = [(0, 10), (0, 20), (0, 30), (0, 40)]
    # Expected result based on documentation: []
    assert max_tasks(tasks_info) == []

def test_max_tasks_negative_task_ids():
    """Tests the case where task IDs are negative."""
    tasks_info = [(-1, 10), (-2, 20), (-3, 30), (-4, 40)]
    # Expected result based on documentation: []
    assert max_tasks(tasks_info) == []

def test_max_tasks_boundary_case_just_meets_deadline():
    """Tests a case where a task exactly meets its deadline."""
    # Task 0: deadline 1, Task 1: deadline 1
    tasks_info = [(1, 10), (1, 20)]
    # Sorted by reward: Task 1 (20), Task 0 (10)
    # Schedule: Task 1 at time 1 (deadline 1 >= 1), Task 0 at time 2 (deadline 1 < 2) -> Wait, the logic is based on index i starting from 1.
    # Task 1 (ID 1, deadline 1) -> i=1. 1 >= 1 (Include ID 1)
    # Task 0 (ID 0, deadline 1) -> i=2. 1 >= 2 (Exclude ID 0)
    # Expected: [1]
    assert max_tasks(tasks_info) == [1]

def test_max_tasks_boundary_case_misses_deadline():
    """Tests a case where the highest reward task misses the deadline."""
    # Task 0: deadline 1, Task 1: deadline 1
    tasks_info = [(1, 10), (1, 20)]
    # Sorted by reward: Task 1 (20), Task 0 (10)
    # Schedule: Task 1 at time 1 (deadline 1 >= 1), Task 0 at time 2 (deadline 1 < 2)
    # Expected: [1]
    assert max_tasks(tasks_info) == [1]

def test_max_tasks_mixed_positive_and_negative_deadlines():
    """Tests a mix of positive and negative deadlines."""
    tasks_info = [(5, 100), (-2, 50), (1, 10)]
    # Task 0: (5, 100), Task 1: (-2, 50), Task 2: (1, 10)
    # Sorted by reward: Task 0 (100