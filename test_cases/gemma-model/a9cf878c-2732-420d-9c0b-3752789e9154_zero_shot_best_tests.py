# no tests generated

# --- New tests from Iteration 2 ---
from unittest.mock import MagicMock
import pytest
from unittest.mock import patch
from source_module import print_max_activities

def test_docstring_example_correctness():
    """
    Test the behavior described in the docstring.
    The expected output is based on the logic:
    start = [1, 3, 0, 5, 8, 5]
    finish = [2, 4, 6, 7, 9, 9]
    
    Initial state: i=0 (activity 0 selected). finish[0] = 2.
    j=0: start[0]=1. 1 >= 2 is False.
    j=1: start[1]=3. 3 >= 2 is True. Select 1. i=1. finish[1] = 4.
    j=2: start[2]=0. 0 >= 4 is False.
    j=3: start[3]=5. 5 >= 4 is True. Select 3. i=3. finish[3] = 7.
    j=4: start[4]=8. 8 >= 7 is True. Select 4. i=4. finish[4] = 9.
    j=5: start[5]=5. 5 >= 9 is False.
    
    Selected indices: 0, 1, 3, 4.
    """
    start = [1, 3, 0, 5, 8, 5]
    finish = [2, 4, 6, 7, 9, 9]
    
    # Capture stdout to check the printed output
    with patch('sys.stdout', new_callable=pytest.mock.MagicMock) as mock_stdout:
        print_max_activities(start, finish)
        
        # Check the printed output content
        captured = mock_stdout.call_args[0][0]
        expected_output = "The following activities are selected:\n0,1,3,4,"
        assert captured == expected_output

def test_empty_input_lists():
    """
    Test the edge case where both start and finish lists are empty.
    The function should handle this gracefully (n=0, loop won't run).
    """
    # FIX: Test the edge case of empty lists.
    start = []
    finish = []
    
    with patch('sys.stdout', new_callable=pytest.mock.MagicMock) as mock_stdout:
        print_max_activities(start, finish)
        
        # Expected output: "The following activities are selected:"
        captured = mock_stdout.call_args[0][0]
        assert captured == "The following activities are selected:"

def test_single_activity():
    """
    Test the case with only one activity.
    start = [10], finish = [20].
    Initial state: i=0 (activity 0 selected). finish[0] = 20.
    Loop runs for j=0.
    j=0: start[0]=10. 10 >= 20 is False.
    Selected indices: 0.
    """
    # FIX: Test the case with a single activity.
    start = [10]
    finish = [20]
    
    with patch('sys.stdout', new_callable=pytest.mock.MagicMock) as mock_stdout:
        print_max_activities(start, finish)
        
        # Expected output: "The following activities are selected:\n0,"
        captured = mock_stdout.call_args[0][0]
        assert captured == "The following activities are selected:\n0,"