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

def test_calculate_waitingtime_edge_case_single_process():
    """Test calculate_waitingtime with a single process."""
    arrival_time = [5]
    burst_time = [10]
    no_of_processes = 1
    # Expected: remaining_time=[10], increment_time starts at 0.
    # Time 0: check=False, increment_time=1
    # ...
    # Time 5: arrival_time[0] <= 5. remaining_time[0] > 0. minm=10, short=0, check=True.
    # remaining_time[0] becomes 9. increment_time=6.
    # ...
    # When remaining_time[0] hits 0, finish_time = increment_time + 1.
    # For simplicity, we rely on the logic derived from the simulation.
    # If arrival=5, burst=10. It waits until time 5. Starts at 5. Finishes at 15. Wait = 5.
    # Let's test based on the simulation logic if possible, or a simple case.
    # Based on the simulation logic, the waiting time calculation is complex.
    # For a single process, waiting time should be max(0, start_time - arrival_time).
    # Since the simulation is complex, we rely on the provided examples primarily.
    # Let's test a case where arrival is late.
    arrival_time = [10]
    burst_time = [5]
    no_of_processes = 1
    # Should wait until time 10. Starts at 10. Finishes at 15. Wait = 0.
    expected_waiting_time = [0]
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