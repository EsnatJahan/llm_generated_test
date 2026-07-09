from __future__ import annotations
import pytest
from source_module import stable_matching

def test_stable_matching_example_from_docstring():
    """
    Tests the stable_matching function with the example provided in the docstring.
    """
    donor_pref = [[0, 1, 3, 2], [0, 2, 3, 1], [1, 0, 2, 3], [0, 3, 1, 2]]
    recipient_pref = [[3, 1, 2, 0], [3, 1, 0, 2], [0, 3, 1, 2], [1, 0, 3, 2]]
    expected_matching = [1, 2, 3, 0]
    assert stable_matching(donor_pref, recipient_pref) == expected_matching

def test_stable_matching_simple_case_n_2():
    """
    Tests a simple case with 2 donors and 2 recipients.
    """
    # Donor 0 prefers [1, 0]
    # Donor 1 prefers [0, 1]
    donor_pref = [[1, 0], [0, 1]]
    # Recipient 0 prefers [0, 1]
    # Recipient 1 prefers [1, 0]
    recipient_pref = [[0, 1], [1, 0]]
    # Expected stable match: Donor 0 -> Recipient 1, Donor 1 -> Recipient 0
    # donor_record[0] = 1, donor_record[1] = 0
    expected_matching = [1, 0]
    assert stable_matching(donor_pref, recipient_pref) == expected_matching

def test_stable_matching_identity_matching():
    """
    Tests a case where the identity matching is stable.
    """
    # Donor i prefers Recipient i
    donor_pref = [[0], [1]]
    # Recipient i prefers Donor i
    recipient_pref = [[0], [1]]
    expected_matching = [0, 1]
    assert stable_matching(donor_pref, recipient_pref) == expected_matching

def test_stable_matching_unstable_case_forcing_switch():
    """
    Tests a case where a switch is required to achieve stability.
    """
    # Donor 0 prefers [1, 0]
    # Donor 1 prefers [0, 1]
    donor_pref = [[1, 0], [0, 1]]
    # Recipient 0 prefers [1, 0] (Prefers Donor 1 over Donor 0)
    # Recipient 1 prefers [0, 1] (Prefers Donor 0 over Donor 1)
    recipient_pref = [[1, 0], [0, 1]]
    # If D0->R0, D1->R1: R0 prefers D1 over D0 (switch needed). R1 prefers D0 over D1 (stable).
    # If D0->R1, D1->R0: R0 prefers D1 over D0 (switch needed). R1 prefers D0 over D1 (stable).
    # The algorithm should find one stable match.
    # Let's trace:
    # D0 proposes R1. R1 accepts D0. (D0->R1, R1_record[1]=0)
    # D1 proposes R0. R0 accepts D1. (D1->R0, R0_record[0]=1)
    # Result: [1, 0]
    expected_matching = [1, 0]
    assert stable_matching(donor_pref, recipient_pref) == expected_matching

def test_stable_matching_n_3_cycle():
    """
    Tests a slightly larger case with a clear cycle structure.
    """
    # Donor 0 prefers [1, 2, 0]
    # Donor 1 prefers [0, 1, 2]
    # Donor 2 prefers [0, 1, 2]
    donor_pref = [[1, 2, 0], [0, 1, 2], [0, 1, 2]]
    # Recipient 0 prefers [2, 1, 0]
    # Recipient 1 prefers [0, 2, 1]
    # Recipient 2 prefers [1, 0, 2]
    recipient_pref

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import stable_matching

def test_stable_matching_docstring_example():
    """
    Test the function against the example provided in the docstring to ensure
    correct implementation of the Gale-Shapley algorithm.
    """
    donor_pref = [[0, 1, 3, 2], [0, 2, 3, 1], [1, 0, 2, 3], [0, 3, 1, 2]]
    recipient_pref = [[3, 1, 2, 0], [3, 1, 0, 2], [0, 3, 1, 2], [1, 0, 3, 2]]
    expected_match = [1, 2, 3, 0]
    assert stable_matching(donor_pref, recipient_pref) == expected_match

def test_stable_matching_n_2_simple_case():
    """
    Test a simple case with 2 donors and 2 recipients to check basic matching logic.
    """
    # Donor 0 prefers [1, 0], Donor 1 prefers [0, 1]
    donor_pref = [[1, 0], [0, 1]]
    # Recipient 0 prefers [0, 1], Recipient 1 prefers [1, 0]
    recipient_pref = [[0, 1], [1, 0]]
    # Expected: D0->R1, D1->R0 (or D0->R0, D1->R1 depending on initial choice,
    # but Gale-Shapley should converge to a stable state)
    # D0 proposes R1. D1 proposes R0. R0 accepts D1. R1 accepts D0.
    # Expected donor_record: [1, 0] (D0 matched to R1, D1 matched to R0)
    expected_match = [1, 0]
    assert stable_matching(donor_pref, recipient_pref) == expected_match

def test_stable_matching_identity_matching():
    """
    Test a case where donors and recipients have identical preferences (identity matching).
    """
    donor_pref = [[0, 1], [0, 1]]
    recipient_pref = [[0, 1], [0, 1]]
    # Expected: D0->R0, D1->R1
    expected_match = [0, 1]
    assert stable_matching(donor_pref, recipient_pref) == expected_match

def test_stable_matching_unstable_case_forcing_switch():
    """
    Test a case designed to force a switch in the Gale-Shapley algorithm,
    ensuring the preference checking logic works correctly.
    """
    # Donor 0 prefers [1, 0]
    # Donor 1 prefers [0, 1]
    donor_pref = [[1, 0], [0, 1]]
    # Recipient 0 prefers [1, 0] (prefers D1 over D0)
    # Recipient 1 prefers [0, 1] (prefers D0 over D1)
    recipient_pref = [[1, 0], [0, 1]]
    # D0 proposes R1. R1 accepts D0. (D0->R1)
    # D1 proposes R0. R0 accepts D1. (D1->R0)
    # Expected donor_record: [1, 0]
    expected_match = [1, 0]
    assert stable_matching(donor_pref, recipient_pref) == expected_match

def test_stable_matching_n_3_cycle_case():
    """
    Test the specific case that previously failed (n=3 cycle). This ensures
    the loop termination and preference comparison logic handles cycles correctly.
    """
    # Based on the docstring example structure, we use a known structure that
    # might induce a cycle or complex matching.
    # Donor 0: [1, 2, 0]
    # Donor 1: [0, 1, 2]
    # Donor 2: [0, 2, 1]
    donor_pref = [[1, 2, 0], [0, 1, 2], [0, 2, 1]]
    # Recipient 0: [1, 2, 0]
    #