import pytest
from source_module import edit_distance


def test_edit_distance_identical_strings():
    """Test case where both strings are identical, distance should be 0."""
    assert edit_distance("hello", "hello") == 0

def test_edit_distance_empty_strings():
    """Test case where both strings are empty, distance should be 0."""
    assert edit_distance("", "") == 0

def test_edit_distance_one_empty_string():
    """Test case where one string is empty, distance should be the length of the other."""
    # edit_distance("", "abc") should be 3 (3 insertions)
    assert edit_distance("", "abc") == 3
    # edit_distance("xyz", "") should be 3 (3 deletions)
    assert edit_distance("xyz", "") == 3

def test_edit_distance_simple_substitution():
    """Test case requiring a single substitution."""
    # A -> B (1 substitution)
    assert edit_distance("a", "b") == 1
    # A -> A (0 substitution)
    assert edit_distance("a", "a") == 0

def test_edit_distance_simple_insertion():
    """Test case requiring a single insertion."""
    # A -> AB (1 insertion)
    assert edit_distance("a", "ab") == 1
    # A -> BA (1 substitution + 1 deletion/insertion depending on path, but min is 2 for this specific case if we follow the DP)
    # A="a", B="ba". edit(1, 2).
    # edit(1, 1) = 1 (sub a->b)
    # edit(1, 2) = min(edit(0, 2)+1, edit(1, 1)+1, edit(0, 1)+cost(a,a))
    # edit(0, 2) = 2
    # edit(1, 1) = 1
    # edit(0, 1) = 1
    # cost(a, a) = 0
    # edit(1, 2) = min(2+1, 1+1, 1+0) = 1. (a -> ba requires 1 insertion: a -> ba)
    assert edit_distance("a", "ba") == 1

def test_edit_distance_simple_deletion():
    """Test case requiring a single deletion."""
    # A -> A (1 deletion)
    assert edit_distance("ab", "a") == 1
    # A -> AB (1 deletion)
    assert edit_distance("ab", "a") == 1

def test_edit_distance_classic_example_food_money():
    """Test the example provided in the docstring (FOOD to MONEY)."""
    # Expected distance is 4 based on the example description.
    # F O O D
    # M O N E Y
    # F->M (1), O->O (0), O->N (1), D->E (1), - -> Y (1) -> Total 4 if we follow the path described.
    # Let's verify the DP result for FOOD and MONEY.
    # F O O D
    # M O N E Y
    # F->M (1), O->O (0), O->N (1), D->E (1), - -> Y (1) -> 4 operations seems plausible.
    assert edit_distance("FOOD", "MONEY") == 4

def test_edit_distance_case_sensitivity():
    """Test edit distance when case differs (counts as substitution)."""
    # A -> a (1 substitution)
    assert edit_distance("A", "a") == 1
    # A -> a (1 substitution)
    assert edit_distance("Apple", "apple") == 1

def test_edit_distance_longer_strings_same_chars():
    """Test longer strings with many matching characters."""
    word_a = "programming"
    word_b = "programing" # One deletion
    assert edit_distance(word_a, word_b) == 1

def test_edit_distance_longer_strings_many_substitutions():
    """Test longer strings requiring multiple substitutions."""
    word_a = "abcdef"
    word_b = "uvwxyz" # 6 substitutions
    assert edit_distance(word_a, word_b) == 6