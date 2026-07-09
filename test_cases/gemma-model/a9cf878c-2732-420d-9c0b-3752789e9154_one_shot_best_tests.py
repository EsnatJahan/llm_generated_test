from unittest.mock import MagicMock
import pytest
from unittest.mock import patch
from source_module import print_max_activities

def test_print_max_activities_from_doctest_example():
    """
    Test the behavior specified in the docstring example.
    This test verifies the exact output format and selection logic for the provided example.
    """
    start = [1, 3, 0, 5, 8, 5]
    finish = [2, 4, 6, 7, 9, 9]
    
    # We capture stdout because the function prints results instead of returning them.
    with patch('sys.stdout', new_callable=pytest.mock.MagicMock) as mock_stdout:
        print_max_activities(start, finish)
        
        # Expected output based on docstring: "The following activities are selected:\n0,1,3,4,"
        # The implementation logic selects indices: 0, 1, 3, 4
        # i=0 (activity 0, finish=2).
        # j=0: start[0]=1 >= finish[0]=2 (False) -> i remains 0
        # j=1: start[1]=3 >= finish[0]=2 (True) -> print 1, i=1
        # j=2: start[2]=0 >= finish[1]=4 (False) -> i remains 1
        # j=3: start[3]=5 >= finish[1]=4 (True) -> print 3, i=3
        # j=4: start[4]=8 >= finish[3]=7 (True) -> print 4, i=4
        # j=5: start[5]=5 >= finish[4]=9 (False) -> i remains 4
        # Final selected indices: 0, 1, 3, 4
        
        # Check the printed output content
        captured = mock_stdout.write.call_args_list[0][0][0]
        expected_output = "The following activities are selected:\n0,1,3,4,"
        assert captured == expected_output

def test_print_max_activities_boundary_case_equal_start_finish():
    """
    Test the boundary condition where start time equals the previous finish time,
    which should allow selection (start[j] >= finish[i]).
    """
    # FIX: This test covers the branch where start[j] == finish[i] (line 19).
    start = [1, 2, 4]
    finish = [2, 3, 5]
    
    with patch('sys.stdout', new_callable=pytest.mock.MagicMock) as mock_stdout:
        print_max_activities(start, finish)
        
        # Trace:
        # i=0 (finish[0]=2). Print 0.
        # j=0: start[0]=1 >= finish[0]=2 (False) -> i=0
        # j=1: start[1]=2 >= finish[0]=2 (True) -> Print 1, i=1
        # j=2: start[2]=4 >= finish[1]=3 (True) -> Print 2, i=2
        
        captured = mock_stdout.write.call_args_list[0][0][0]
        expected_output = "The following activities are selected:\n0,1,2,"
        assert captured == expected_output

def test_print_max_activities_no_activities():
    """
    Test the edge case where the input lists are empty (n=0).
    This tests the initial setup and loop conditions.
    """
    # FIX: This tests the case where n=0, ensuring the initial print and loop are skipped correctly.
    start = []
    finish = []
    
    with patch('sys.stdout', new_callable=pytest.mock.MagicMock) as mock_stdout:
        print_max_activities(start, finish)
        
        # Expected output: "The following activities are selected:" (i=0 print is skipped if n=0, but let's check logic)
        # n=0. print("The following activities are selected:") runs.
        # i=0. print(0, end=",") runs.
        # loop range(0) does not run.
        expected_output = "The following activities are selected:\n0,"