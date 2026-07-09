from __future__ import annotations
import pytest
from source_module import stable_matching

def test_stable_matching_example_from_docstring():
    """Tests the stable matching function with the example provided in the docstring."""
    donor_pref = [[0, 1, 3, 2], [0, 2, 3, 1], [1, 0, 2, 3], [0, 3, 1, 2]]
    recipient_pref = [[3, 1, 2, 0], [3, 1, 0, 2], [0, 3, 1, 2], [1, 0, 3, 2]]
    expected_matching = [1, 2, 3, 0]
    assert stable_matching(donor_pref, recipient_pref) == expected_matching

def test_stable_matching_simple_case_n_2():
    """Tests a very simple case with 2 donors and 2 recipients."""
    # Donor 0 prefers [0, 1], Donor 1 prefers [0, 1]
    # Recipient 0 prefers [1, 0], Recipient 1 prefers [0, 1]
    donor_pref = [[0, 1], [0, 1]]
    recipient_pref = [[1, 0], [0, 1]]
    # Expected stable match: Donor 0 -> Recipient 0, Donor 1 -> Recipient 1 (or vice versa depending on tie-breaking,
    # but the algorithm should converge to a stable state)
    # Let's trace:
    # 1. Donor 0 proposes to Recipient 0. Match (D0:R0). Unmatched: [1].
    # 2. Donor 1 proposes to Recipient 0. Recipient 0 prefers D1 over D0 (1 > 0). Recipient 0 accepts D1.
    #    Match (D1:R0). D0 becomes unmatched. Unmatched: [0].
    # 3. Donor 0 proposes to Recipient 1. Match (D0:R1).
    # Expected result: [0, 1] (Donor 0 matched to Recipient 1, Donor 1 matched to Recipient 0)
    expected_matching = [1, 0] # Donor 0 -> Recipient 1, Donor 1 -> Recipient 0
    assert stable_matching(donor_pref, recipient_pref) == expected_matching

def test_stable_matching_donor_dominance():
    """Tests a case where one donor strongly prefers one recipient."""
    # Donor 0 only wants Recipient 0
    # Donor 1 is flexible
    donor_pref = [[0, 1], [0, 1]]
    # Recipient 0 strongly prefers Donor 0
    recipient_pref = [[0, 1], [1, 0]]
    # Expected: D0 -> R0, D1 -> R1
    expected_matching = [0, 1]
    assert stable_matching(donor_pref, recipient_pref) == expected_matching

def test_stable_matching_recipient_dominance():
    """Tests a case where one recipient strongly prefers one donor."""
    # Donor 0 is flexible
    donor_pref = [[0, 1], [0, 1]]
    # Recipient 0 only wants Donor 0
    recipient_pref = [[0, 1], [0, 1]]
    # Expected: D0 -> R0, D1 -> R1
    expected_matching = [0, 1]
    assert stable_matching(donor_pref, recipient_pref) == expected_matching

def test_stable_matching_n_3_complex():
    """Tests a slightly larger, more complex scenario (N=3)."""
    # Donor preferences:
    # D0: [0, 1, 2]
    # D1: [0, 2, 1]
    # D2: [1, 0, 2]
    donor_pref = [[0, 1, 2], [0, 2, 1], [1, 0, 2]]
    # Recipient preferences:
    # R0: [1, 0, 2]
    # R1: [0, 2, 1]
    # R2: [2, 1, 0]