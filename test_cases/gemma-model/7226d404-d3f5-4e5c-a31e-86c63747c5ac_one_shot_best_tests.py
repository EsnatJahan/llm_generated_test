import pytest
from source_module import DFA

def test_dfa_accepts_simple_string():
    """Test DFA accepting a simple string that leads to a final state."""
    # Transitions: {state: {input_symbol: next_state}}
    # Start: 0, Final: [2], String: "01"
    transitions = [
        {'0': 1, '1': 2},  # State 0 transitions
        {'0': 0, '1': 2},  # State 1 transitions
        {'0': 3, '1': 2}   # State 2 transitions
    ]
    start = 0
    final = [2]
    string = "01"
    assert DFA(transitions, start, final, string) is True

def test_dfa_rejects_string_leading_to_dead_end():
    """Test DFA rejecting a string that leads to a transition with None."""
    # Transitions: State 0 can go to 1 on '0', but State 1 has no transition for '1'
    transitions = [
        {'0': 1, '1': None},  # State 0 transitions
        {'0': 0, '1': None},  # State 1 transitions (dead end)
        {'0': 2, '1': 2}      # State 2 transitions
    ]
    start = 0
    final = [2]
    string = "01"
    assert DFA(transitions, start, final, string) is False

def test_dfa_rejects_string_ending_in_non_final_state():
    """Test DFA rejecting a string that ends in a non-final state."""
    # Transitions: State 0 -> 1 -> 0. Final state is [2].
    transitions = [
        {'0': 1, '1': 0},  # State 0 transitions
        {'0': 0, '1': 1},  # State 1 transitions
        {'0': 3, '1': 2}   # State 2 transitions (Final)
    ]
    start = 0
    final = [2]
    string = "00"  # Path: 0 -> 1 -> 0. Ends in state 0.
    assert DFA(transitions, start, final, string) is False

def test_dfa_accepts_empty_string_if_start_is_final():
    """Test DFA with an empty string, accepting if the start state is final."""
    # If string is empty, the loop doesn't run. We check if start state is final.
    transitions = [
        {'0': 1, '1': 2},
        {'0': 0, '1': 2},
        {'0': 3, '1': 2}
    ]
    start = 2
    final = [2]
    string = ""
    assert DFA(transitions, start, final, string) is True

def test_dfa_rejects_empty_string_if_start_is_not_final():
    """Test DFA with an empty string, rejecting if the start state is not final."""
    transitions = [
        {'0': 1, '1': 2},
        {'0': 0, '1': 2},
        {'0': 3, '1': 2}
    ]
    start = 0
    final = [2]
    string = ""
    assert DFA(transitions, start, final, string) is False

def test_dfa_handles_single_character_acceptance():
    """Test DFA accepting a single character transition to a final state."""
    # Start 0, Final [1]. String "0" leads to state 1.