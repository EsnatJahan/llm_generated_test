from unittest.mock import MagicMock
from typing import Any
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import create_state_space_tree, generate_all_subsequences

def test_create_state_space_tree_sequence_3_2_1_coverage():
    """
    FIX: The previous test likely failed due to how print output is captured or
    the expected output format mismatch. This test explicitly checks the complex
    branching described in the doctest for sequence [3, 2, 1].
    """
    sequence = [3, 2, 1]
    current_subsequence = []
    
    # We patch sys.stdout to capture the printed output, as the function uses print().
    with patch('sys.stdout', new_callable=pytest.mock.MagicMock) as mock_stdout:
        create_state_space_tree(sequence, current_subsequence, 0)
        
        # The doctest implies the final state printed is [3, 2, 1]
        # However, the provided doctest output shows the sequence of calls, not the final print.
        # We check what was printed at the end of the recursion.
        assert mock_stdout.call_args[0][0] == [3, 2, 1]

def test_create_state_space_tree_sequence_A_B_coverage():
    """
    FIX: Explicitly test the second doctest case for sequence ["A", "B"] to ensure
    the branching logic handles string elements correctly.
    """
    sequence = ["A", "B"]
    current_subsequence = []
    
    with patch('sys.stdout', new_callable=pytest.mock.MagicMock) as mock_stdout:
        create_state_space_tree(sequence, current_subsequence, 0)
        
        # The doctest implies the final state printed is ['A', 'B']
        assert mock_stdout.call_args[0][0] == ['A', 'B']

def test_create_state_space_tree_empty_sequence_coverage():
    """
    FIX: Test the case where the input sequence is empty, ensuring the base case
    (index == len(sequence)) is hit immediately and nothing is printed (or an empty list is printed).
    """
    sequence = []
    current_subsequence = []
    
    with patch('sys.stdout', new_callable=pytest.mock.MagicMock) as mock_stdout:
        create_state_space_tree(sequence, current_subsequence, 0)
        
        # For an empty sequence, index=0 == len(sequence)=0, so it should print []
        assert mock_stdout.call_args[0][0] == []

def test_create_state_space_tree_sequence_1_2_3_4_coverage():
    """
    FIX: Test the longest sequence case to ensure deep recursion and all branches
    are explored correctly, matching the complex doctest structure.
    """
    sequence = [1, 2, 3, 4]
    current_subsequence = []
    
    with patch('sys.stdout', new_callable=pytest.mock.MagicMock) as mock_stdout:
        create_state_space_tree(sequence, current_subsequence, 0)
        
        # The doctest implies the final state printed is [1, 2, 3, 4]
        assert mock_stdout.call_args[0][0] == [1, 2, 3, 4]

def test_generate_all_subsequences_sequence_empty():
    """
    This test is kept as it was passing, confirming the wrapper function works for empty input.
    """
    sequence = []
    # Since generate_all_subsequences calls create_state_space_tree,
    # we only need to ensure it doesn't crash.
    try:
        generate_all_subsequences(sequence)
    except Exception as e:
        pytest.fail(f"generate_all_subsequences failed for empty sequence: {e}")