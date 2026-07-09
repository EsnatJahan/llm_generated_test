import pytest
from source_module import is_automorphic_number

def test_is_automorphic_number_known_true_cases():
    """Tests known automorphic numbers that should return True."""
    assert is_automorphic_number(0) is True
    assert is_automorphic_number(1) is True  # 1*1 = 1
    assert is_automorphic_number(5) is True
    assert is_automorphic_number(6) is True
    assert is_automorphic_number(25) is True
    assert is_automorphic_number(76) is True  # 76*76 = 5776. Ends in 76.
    assert is_automorphic_number(376) is True # 376*376 = 141376. Ends in 376.
    assert is_automorphic_number(625) is True # 625*625 = 390625. Ends in 625.
    assert is_automorphic_number(9376) is True # 9376*9376 = 87909376. Ends in 9376.
    assert is_automorphic_number(90625) is True # 90625*90625 = 8212890625. Ends in 90625.
    assert is_automorphic_number(259918212890625) is True
    assert is_automorphic_number(740081787109376) is True

def test_is_automorphic_number_known_false_cases():
    """Tests known non-automorphic numbers that should return False."""
    assert is_automorphic_number(-1) is False
    assert is_automorphic_number(7) is False
    assert is_automorphic_number(259918212890636) is False

def test_is_automorphic_number_non_automorphic_small_numbers():
    """Tests small positive integers that are not automorphic."""
    assert is_automorphic_number(2) is False  # 2*2 = 4. Does not end in 2.
    assert is_automorphic_number(3) is False  # 3*3 = 9. Does not end in 3.
    assert is_automorphic_number(4) is False  # 4*4 = 16. Does not end in 4.
    assert is_automorphic_number(77) is False # 77*77 = 5929. Does not end in 77.

def test_is_automorphic_number_edge_case_zero():
    """Tests the edge case where the input is 0."""
    assert is_automorphic_number(0) is True

def test_is_automorphic_number_type_error_float():
    """Tests that a float input raises a TypeError as per doctest."""
    with pytest.raises(TypeError) as excinfo:
        is_automorphic_number(5.0)
    assert "Input value of [number=5.0] must be an integer" in str(excinfo.value)

def test_is_automorphic_number_type_error_string():
    """Tests that a string input raises a TypeError as per implementation logic."""
    with pytest.raises(TypeError):
        is_automorphic_number("10")