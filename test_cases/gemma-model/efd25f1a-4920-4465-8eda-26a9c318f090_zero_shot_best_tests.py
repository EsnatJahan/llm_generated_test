import pytest
from source_module import dna

def test_dna_standard_case_1():
    """Test dna function with the first example from doctests."""
    assert dna("GCTA") == 'CGAT'

def test_dna_standard_case_2():
    """Test dna function with the second example from doctests."""
    assert dna("ATGC") == 'TACG'

def test_dna_standard_case_3():
    """Test dna function with the third example from doctests."""
    assert dna("CTGA") == 'GACT'

def test_dna_invalid_strand_contains_invalid_chars():
    """Test dna function raises ValueError when input contains characters other than ATCG."""
    with pytest.raises(ValueError, match="Invalid Strand"):
        dna("GFGG")

def test_dna_empty_string():
    """Test dna function with an empty string input."""
    # An empty string contains 0 DNA characters, length is 0. 0 == 0.
    # translate on an empty string returns an empty string.
    assert dna("") == ""

def test_dna_strand_with_only_valid_chars():
    """Test dna function with a strand composed only of valid DNA bases."""
    # Test a sequence that should map correctly
    # A -> T, T -> A, C -> G, G -> C
    # Input: ATCG -> TAGC
    assert dna("ATCG") == "TAGC"

def test_dna_strand_with_mixed_case_input():
    """Test dna function behavior with mixed case input (should fail validation if case sensitive)."""
    # The validation checks for [ATCG]. If input is mixed case, it should fail validation.
    with pytest.raises(ValueError, match="Invalid Strand"):
        dna("aTGC")

def test_dna_strand_with_only_invalid_chars():
    """Test dna function raises ValueError when input contains only invalid characters."""
    with pytest.raises(ValueError, match="Invalid Strand"):
        dna("XYZ")