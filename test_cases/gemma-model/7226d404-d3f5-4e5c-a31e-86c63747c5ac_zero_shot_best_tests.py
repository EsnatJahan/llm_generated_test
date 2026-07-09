import pytest
from source_module import DFA

def test_dfa_accepts_valid_string_ending_in_final_state():
    """Test DFA accepts a string that leads to a final state."""
    transitions = [
        ['0', '1'],  # Start state transitions
        ['0', '2'],  # State 0 transitions
        ['3', '3']   # State 1 transitions
    ]
    start = 0
    final = [3]
    string = "00"  # Path: 0 -> 0 -> 0 (Wait, let's trace based on transitions)
    # Trace:
    # i=0, char='0'. cur=0. transitions[0]['0'] is '0'. cur becomes '0'.
    # i=1, char='0'. cur='0'. transitions['0']['0'] is '0'. cur becomes '0'.
    # End of string. cur='0'. Is '0' in final [3]? No. This test setup is flawed for acceptance.

    # Let's redefine transitions for a clear path to final state 3
    transitions_valid = [
        ['0', '1'],  # State 0 transitions
        ['3', '2'],  # State 1 transitions
        ['3', '3']   # State 2 transitions
    ]
    start_valid = 0
    final_valid = [3]
    string_valid = "012"
    # Trace:
    # i=0, char='0'. cur=0. transitions[0]['0'] is '1'. cur becomes '1'.
    # i=1, char='1'. cur=1. transitions[1]['1'] is '2'. cur becomes '2'.
    # i=2, char='2'. cur=2. transitions[2]['2'] is '3'. cur becomes '3'.
    # End of string. cur='3'. Is '3' in final [3]? Yes. Should return True.
    assert DFA(transitions_valid, start_valid, final_valid, string_valid) is True

def test_dfa_rejects_string_leading_to_non_final_state():
    """Test DFA rejects a string that ends in a non-final state."""
    transitions = [
        ['0', '1'],  # State 0 transitions
        ['0', '2']   # State 1 transitions
    ]
    start = 0
    final = [3]
    string = "01"
    # Trace:
    # i=0, char='0'. cur=0. transitions[0]['0'] is '1'. cur becomes '1'.
    # i=1, char='1'. cur=1. transitions[1]['1'] is '2'. cur becomes '2'.
    # End of string. cur='2'. Is '2' in final [3]? No. Should return False.
    assert DFA(transitions, start, final, string) is False

def test_dfa_rejects_string_with_missing_transition():
    """Test DFA returns False if a transition is undefined (None)."""
    transitions = [
        ['0', '1'],  # State 0 transitions
        [None, '2']  # State 1 has no transition for '0'
    ]
    start = 0
    final = [3]
    string = "00"
    # Trace:
    # i=0, char='0'. cur=0. transitions[0]['0'] is '1'. cur becomes '1'.
    # i=1, char='0'. cur=1. transitions[1]['0'] is None. Should return False immediately.
    assert DFA(transitions, start, final, string) is False

def test_dfa_empty_string_starts_at_final_state():
    """Test DFA with an empty string where the start state is a final state."""
    transitions = [
        ['0', '1']
    ]
    start = 1
    final = [1]
    string = ""
    # Trace:
    # num = 0. Loop for string does not run. cur = start = 1.
    # Check final states: cur=1. Is 1 in final [1]? Yes. Should return True.
    assert DFA(transitions, start, final, string) is True

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import DFA

def test_dfa_accepts_valid_string_ending_in_final_state():
    """
    Test case for a successful DFA traversal where the final state is reached.
    This covers the main success path.
    """
    # Setup: Transitions map (State -> Input Symbol -> Next State)
    # States: 0, 1, 2
    # Start: 0, Final: [2]
    transitions = [
        {'0': 1, '1': 2},  # From state 0
        {'0': 0, '1': 2},  # From state 1
        {'0': 2, '1': 2}   # From state 2
    ]
    start = 0
    final = [2]
    string = "01"  # Path: 0 -> 1 -> 2 (Final)

    assert DFA(transitions, start, final, string) is True

def test_dfa_rejects_string_leading_to_non_final_state():
    """
    Test case for a string that leads to a state that is not a final state.
    This targets the failure path where the loop completes but the final check fails.
    """
    # Setup: Transitions map
    # States: 0, 1, 2
    # Start: 0, Final: [2]
    transitions = [
        {'0': 1, '1': 0},  # From state 0
        {'0': 1, '1': 2},  # From state 1
        {'0': 0, '1': 1}   # From state 2
    ]
    start = 0
    final = [2]
    string = "00"  # Path: 0 -> 1 -> 1 (Not Final)

    assert DFA(transitions, start, final, string) is False

def test_dfa_rejects_string_with_missing_transition():
    """
    Test case to explicitly cover the branch where transitions[cur][string[i]] is None.
    This addresses the failure path identified by the error message.
    """
    # Setup: Transitions map where a transition is missing (None)
    # States: 0, 1
    # Start: 0, Final: [1]
    transitions = [
        {'0': 1, '1': None},  # From state 0: '1' transition is missing
        {'0': 0, '1': 1}      # From state 1
    ]
    start = 0
    final = [1]
    string = "1"  # Path: 0 --'1'--> None

    assert DFA(transitions, start, final, string) is False

def test_dfa_empty_string_starts_at_final_state():
    """
    Test case for the edge case of an empty input string.
    This path should pass if the start state is in the final set.
    (This was marked as passing previously, but we re-verify the logic path).
    """
    # Setup: Transitions don't matter for empty string, only the final check matters.
    transitions = [{'0': 0}]
    start = 2
    final = [2]
    string = ""

    # Logic trace: num=0. Loop 1 (for i in range(0)) is skipped.
    # Loop 2: cur=2. i=0. cur == final[0] (2 == 2) -> returns True.
    assert DFA(transitions, start, final, string) is True

def test_dfa_final_state_reached_at_last_step():
    """
    Test case specifically targeting the logic path where the transition leads exactly
    to a final state on the last character, ensuring the loop completes correctly.
    This covers the branch leading to the final check succeeding.
    """
    # Setup: Transitions map
    # States: 0, 1
    # Start: 0, Final: [1]
    transitions = [
        {'0': 1, '1': 1},  # From state 0
        {'0': 0, '1': 0}   # From state 1
    ]
    start = 0
    final = [1]
    string = "0"  # Path: 0 -> 1 (Final)

    # Logic trace: