import pytest
from source_module import compute_transform_tables, assemble_transformation

def test_compute_transform_tables_example_cat_to_cut():
    """Tests compute_transform_tables with the documented example 'cat' to 'cut'."""
    costs, operations = compute_transform_tables("cat", "cut", 1, 2, 3, 3)

    # Verify costs based on documentation
    assert costs[0][:4] == [0, 3, 6, 9]
    assert costs[2][:4] == [6, 4, 3, 6]

    # Verify operations based on documentation
    assert operations[0][:4] == ['0', 'Ic', 'Iu', 'It']
    assert operations[3][:4] == ['Dt', 'Dt', 'Rtu', 'Ct']

def test_compute_transform_tables_empty_strings():
    """Tests compute_transform_tables with empty source and destination strings."""
    costs, operations = compute_transform_tables("", "", 1, 2, 3, 3)
    assert costs == [[0]]
    assert operations == [['0']]

def test_compute_transform_tables_identical_strings():
    """Tests compute_transform_tables when source and destination strings are identical."""
    # If source == destination, the optimal path should only use copy operations.
    source = "abc"
    dest = "abc"
    copy_cost = 1
    replace_cost = 10
    delete_cost = 10
    insert_cost = 10
    
    costs, operations = compute_transform_tables(source, dest, copy_cost, replace_cost, delete_cost, insert_cost)
    
    # For "abc" to "abc", we expect 3 copy operations (C)
    # The cost should be 3 * copy_cost
    assert costs[3][3] == 3 * copy_cost
    
    # Check if the operation sequence involves only copies (C)
    # This is hard to assert precisely without tracing the full DP, 
    # but we check the final cost structure.

def test_compute_transform_tables_simple_insert_only():
    """Tests a case where only insertions are required."""
    source = "a"
    dest = "ab"
    copy_cost = 1
    replace_cost = 10
    delete_cost = 10
    insert_cost = 1
    
    costs, operations = compute_transform_tables(source, dest, copy_cost, replace_cost, delete_cost, insert_cost)
    
    # Expected cost: Delete 'a' (10) + Insert 'a' (1) + Insert 'b' (1) = 12 (if we follow D+I path)
    # Or, the DP should find the optimal path.
    # Path: Delete 'a' (cost 10) -> Insert 'a' (cost 1) -> Insert 'b' (cost 1) -> Total 12
    # Or: Insert 'a' (cost 1) -> Copy 'a' (cost 1) -> Insert 'b' (cost 1) -> Total 3
    
    # Let's rely on the DP logic for the expected minimum cost.
    # For "a" -> "ab":
    # costs[1][2] should be the minimum.
    # If we insert 'b' after 'a' (which is copied/matched):
    # Cost(a->a) + Insert('b') = copy_cost + insert_cost = 1 + 1 = 2.
    assert costs[1][2] == 2

def test_assemble_transformation_empty_case():
    """Tests assemble_transformation for empty input tables."""
    ops = [['0']]
    x = len(ops) - 1
    y = len(ops[0]) - 1
    result = assemble_transformation(ops, x, y)
    assert result == []

def test_assemble_transformation_copy_operation():
    """Tests assemble_transformation when the operation is a Copy (C)."""
    ops = [
        ['0', 'Ic'],
        ['Dc', 'Cc']
    ]
    x = 1
    y = 1
    result = assemble_transformation(ops, x, y)
    assert result == ['Cc']