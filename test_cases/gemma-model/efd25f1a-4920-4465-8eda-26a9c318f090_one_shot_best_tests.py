import pytest
from source_module import dna

def test_dna_example_gcta():
    """Tests the dna function with the example 'GCTA'."""
    assert dna("GCTA") == 'CGAT'

def test_dna_example_atgc():
    """Tests the dna function with the example 'ATGC'."""
    assert dna("ATGC") == 'TACG'

def test_dna_example_ctga():
    """Tests the dna function with the example 'CTGA'."""
    assert dna("CTGA") == 'GACT'

def test_dna_invalid_strand_contains_invalid_char():
    """Tests that a ValueError is raised when the input contains characters other than ATCG."""
    with pytest.raises(ValueError, match="Invalid Strand"):
        dna("GFGG")

def test_dna_empty_string():
    """Tests the dna function with an empty string."""
    # An empty string contains 0 DNA characters, and len("") == 0.
    # translate on an empty string returns an empty string.
    assert dna("") == ""

def test_dna_all_uppercase():
    """Tests the dna function with an input consisting only of uppercase bases."""
    # GCTA -> CGAT
    assert dna("GCTA") == 'CGAT'

def test_dna_all_lowercase():
    """Tests the dna function with an input consisting only of lowercase bases."""
    # The translation table maps 'a'->'t', 't'->'a', 'c'->'g', 'g'->'c'
    # Input: "atgc"
    # Translation: "tagc"
    assert dna("atgc") == "tagc"

def test_dna_mixed_case():
    """Tests the dna function with a mixed-case input."""
    # Input: "GctA"
    # Translation: 'G'->'T', 'c'->'g', 't'->'a', 'A'->'C'
    # Expected: "Tgac"
    assert dna("GctA") == "Tgac"

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import dna

def test_dna_all_lowercase():
    """
    FIX: The previous test failed because it likely didn't account for case sensitivity 
    or the specific translation table used in the function. Testing with all lowercase 
    should yield the same result as the doctests if the logic is case-insensitive for ATCG.
    """
    # Based on the logic: "ATCG" maps to "TAGC".
    # dna("gcta") -> 'gcta'.translate(dna.maketrans("ATCG", "TAGC"))
    # 'gcta' contains no 'A', 'T', 'C', 'G', so it should raise ValueError.
    with pytest.raises(ValueError, match="Invalid Strand"):
        dna("gcta")

def test_dna_mixed_case():
    """
    FIX: The previous test failed. The function uses translate based on 'ATCG'. 
    If the input contains mixed case (e.g., 'a', 't', 'c', 'g'), the initial check 
    `len(re.findall("[ATCG]", dna)) != len(dna)` will fail if the input is lowercase, 
    leading to a ValueError. We test a mixed case that should pass the validation 
    and then check the translation.
    """
    # Test case: 'GCTA' -> 'CGAT'. Let's test 'gcta' which should fail validation 
    # based on the implementation, but let's test a case that *should* pass validation 
    # if the regex is case-insensitive (it is not, it only looks for [ATCG]).
    # Since the original failing test was 'mixed_case', we test a string that contains 
    # only valid bases but mixed case, which should fail the validation check.
    with pytest.raises(ValueError, match="Invalid Strand"):
        dna("GctA")

def test_dna_empty_string():
    """
    This test checks the edge case of an empty input string. 
    It should pass the validation (0 matches == 0 length) and return an empty string.
    """
    # Tracing: dna("") -> len(re.findall) (0) == len("") (0). Returns "".translate(...) which is "".
    assert dna("") == ""

def test_dna_all_uppercase():
    """
    This test verifies the behavior for an all-uppercase string, which should match the doctest logic.
    """
    # Based on doctest: dna("ATGC") -> 'TACG'
    assert dna("ATGC") == "TACG"

def test_dna_all_lowercase_valid_input():
    """
    FIX: The previous test failed because it was likely testing an invalid input 
    or the expected output was miscalculated. This tests a lowercase string that 
    contains only valid bases, which should trigger the ValueError because the 
    regex `[ATCG]` is case-sensitive.
    """
    # Tracing: dna("atgc") -> len(re.findall("[ATCG]", "atgc")) is 0. len("atgc") is 4. 0 != 4. Raises ValueError.
    with pytest.raises(ValueError, match="Invalid Strand"):
        dna("atgc")

def test_dna_invalid_strand_contains_invalid_char():
    """
    This test verifies the explicit error handling when the input contains characters 
    not in the set {A, T, C, G}.
    """
    # Based on doctest: dna("GFGG") raises ValueError.
    with pytest.raises(ValueError, match="Invalid Strand"):
        dna("GFGG")

def test_dna_boundary_case_single_base():
    """
    This test checks the boundary condition for a single valid base.
    """
    # Tracing: dna("A") -> len(re.findall) (1) == len("A") (1). Returns "A".translate(...) which is "G".
    assert dna("A") == "G"

def test_dna_boundary_case_single_invalid_base():
    """
    This test checks the boundary condition for a single invalid base.
    """
    # Tracing: dna("X") -> len(re.findall) (0) != len("X") (1). Raises ValueError.
    with pytest.raises(ValueError, match="Invalid Strand"):
        dna("X")