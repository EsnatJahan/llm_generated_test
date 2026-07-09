import pytest
from source_module import calculate_waitingtime, calculate_turnaroundtime, calculate_average_times

def test_calculate_waitingtime_example_1():
    """Test calculate_waitingtime with the first doctest example."""
    arrival_time = [1, 2, 3, 4]
    burst_time = [3, 3, 5, 1]
    no_of_processes = 4
    expected_waiting_time = [0, 3, 5, 0]
    assert calculate_waitingtime(arrival_time, burst_time, no_of_processes) == expected_waiting_time

def test_calculate_waitingtime_example_2():
    """Test calculate_waitingtime with the second doctest example."""
    arrival_time = [1, 2, 3]
    burst_time = [2, 5, 1]
    no_of_processes = 3
    expected_waiting_time = [0, 2, 0]
    assert calculate_waitingtime(arrival_time, burst_time, no_of_processes) == expected_waiting_time

def test_calculate_waitingtime_example_3():
    """Test calculate_waitingtime with the third doctest example."""
    arrival_time = [2, 3]
    burst_time = [5, 1]
    no_of_processes = 2
    expected_waiting_time = [1, 0]
    assert calculate_waitingtime(arrival_time, burst_time, no_of_processes) == expected_waiting_time

def test_calculate_waitingtime_edge_case_all_same_burst():
    """Test calculate_waitingtime where all burst times are the same."""
    arrival_time = [0, 0]
    burst_time = [5, 5]
    no_of_processes = 2
    # Process 0 starts at t=0, finishes at t=5. Waiting time = 0.
    # Process 1 starts at t=5, finishes at t=10. Waiting time = 5.
    expected_waiting_time = [0, 5]
    assert calculate_waitingtime(arrival_time, burst_time, no_of_processes) == expected_waiting_time

def test_calculate_waitingtime_edge_case_arrival_time_spread():
    """Test calculate_waitingtime with widely spread arrival times."""
    arrival_time = [10, 100]
    burst_time = [2, 1]
    no_of_processes = 2
    # P0 starts at t=10, finishes at t=12. WT = 0.
    # P1 starts at t=100, finishes at t=101. WT = 1.
    expected_waiting_time = [0, 1]
    assert calculate_waitingtime(arrival_time, burst_time, no_of_processes) == expected_waiting_time

def test_calculate_turnaroundtime_example_1():
    """Test calculate_turnaroundtime with the first doctest example."""
    burst_time = [3, 3, 5, 1]
    no_of_processes = 4
    waiting_time = [0, 3, 5, 0]
    expected_turnaround_time = [3, 6, 10, 1]
    assert calculate_turnaroundtime(burst_time, no_of_processes, waiting_time) == expected_turnaround_time

def test_calculate_turnaroundtime_example_2():
    """Test calculate_turnaroundtime with the second doctest example."""
    burst_time = [3, 3]
    no_of_processes = 2
    waiting_time = [0, 3]
    expected_turnaround_time = [3, 6]
    assert calculate_turnaroundtime(burst_time, no_of_processes, waiting_time) == expected_turnaround_time

def test_calculate_turnaroundtime_example_3():
    """Test calculate_turnaroundtime with the third doctest example."""
    burst_time = [8, 10, 1]
    no_of_processes = 3
    waiting_time = [1, 0, 3]
    expected_turnaround_time = [9, 10, 4]