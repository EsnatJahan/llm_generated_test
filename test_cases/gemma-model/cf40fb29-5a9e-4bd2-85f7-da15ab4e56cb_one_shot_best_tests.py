import pytest
from source_module import atbash

def test_atbash_example_from_docstring():
    """Tests the example provided in the docstring: 'Attack at dawn --> Zggzxp zg wzdm'"""
    input_str = "Attack at dawn"
    expected_output = "Zggzxp zg wzdm"
    assert atbash(input_str) == expected_output

def test_atbash_all_uppercase():
    """Tests the Atbash cipher with an all-uppercase string."""
    input_str = "ABC"
    # A -> Z, B -> Y, C -> X
    expected_output = "ZYX"
    assert atbash(input_str) == expected_output

def test_atbash_all_lowercase():
    """Tests the Atbash cipher with an all-lowercase string."""
    input_str = "abc"
    # a -> z, b -> y, c -> x
    expected_output = "zyx"
    assert atbash(input_str) == expected_output

def test_atbash_mixed_case():
    """Tests the Atbash cipher with a mixed-case string."""
    input_str = "AbC dEf"
    # A -> Z, b -> y, C -> X, d -> w, E -> V, f -> u
    expected_output = "ZyX wVu"
    assert atbash(input_str) == expected_output

def test_atbash_with_numbers_and_symbols():
    """Tests that non-alphabetic characters are preserved."""
    input_str = "Hello 123!"
    # H->S, e->v, l->o, l->o, o->l, space, 1, 2, 3, !
    expected_output = "Svool 123!"
    assert atbash(input_str) == expected_output

def test_atbash_empty_string():
    """Tests the behavior with an empty input string."""
    input_str = ""
    expected_output = ""
    assert atbash(input_str) == expected_output

def test_atbash_single_character_upper():
    """Tests the Atbash cipher with a single uppercase letter."""
    input_str = "A"
    expected_output = "Z"
    assert atbash(input_str) == expected_output

def test_atbash_single_character_lower():
    """Tests the Atbash cipher with a single lowercase letter."""
    input_str = "z"
    expected_output = "a"
    assert atbash(input_str) == expected_output

def test_atbash_boundary_case_a_to_z():
    """Tests the boundary case where 'a' maps to 'z' and 'z' maps to 'a'."""
    input_str = "azAZ"
    # a->z, z->a, A->Z, Z->A
    expected_output = "zAza"
    assert atbash(input_str) == expected_output

def test_atbash_long_string():
    """Tests the Atbash cipher with a longer string."""
    input_str = "Python Programming"
    # P->K, y->b, t->g, h->s, o->l, n->m, space, P->K, r->i, o->l, g->t, r->i, a->z, m->n, m->n, i->r, n->m, g->t
    expected_output = "Kbslmn Gitilz nnmrmt"
    assert atbash(input_str) == expected_output