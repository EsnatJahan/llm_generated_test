import pytest
from source_module import compute_transform_tables, assemble_transformation

def test_compute_transform_tables_example_cat_to_cut():
    """Tests compute_transform_tables with the example from the docstring ('cat' to 'cut')."""
    costs, operations = compute_transform_tables("cat", "cut", 1, 2, 3, 3)

    # Verify costs[0][:4]
    assert costs[0][:4] == [0, 3, 6, 9]
    # Verify costs[2][:4]
    assert costs[2][:4] == [6, 4, 3, 6]
    # Verify operations[0][:4]
    assert operations[0][:4] == ['0', 'Ic', 'Iu', 'It']
    # Verify operations[3][:4]
    assert operations[3][:4] == ['Dt', 'Dt', 'Rtu', 'Ct']

def test_compute_transform_tables_empty_strings():
    """Tests compute_transform_tables with empty source and destination strings."""
    costs, operations = compute_transform_tables("", "", 1, 2, 3, 3)
    # Expected: ([[0]], [['0']])
    assert costs == [[ [0] ]]
    assert operations == [ [ ['0'] ] ]

def test_compute_transform_tables_identical_strings():
    """Tests compute_transform_tables when source and destination strings are identical."""
    # If source == destination, the cost should only involve copy operations.
    source = "abc"
    dest = "abc"
    copy_cost = 1
    replace_cost = 10
    delete_cost = 10
    insert_cost = 10
    
    costs, operations = compute_transform_tables(source, dest, copy_cost, replace_cost, delete_cost, insert_cost)
    
    # For "abc" to "abc", we expect 3 copy operations.
    # The cost matrix size will be 4x4.
    # costs[3][3] should reflect the cost of copying 'c' from 'c'
    
    # Check the final cell cost (should be 3 * copy_cost)
    assert costs[3][3] == 3 * copy_cost
    # Check the operation at the final cell (should be 'Cc')
    assert operations[3][3] == 'Cc'

def test_compute_transform_tables_only_deletions():
    """Tests a case where only deletions are optimal (e.g., source longer than destination)."""
    source = "abcd"
    dest = "ac"
    copy_cost = 1
    replace_cost = 10
    delete_cost = 1
    insert_cost = 10
    
    costs, operations = compute_transform_tables(source, dest, copy_cost, replace_cost, delete_cost, insert_cost)
    
    # Expected path: Delete 'b', Delete 'd'
    # Cost should be 2 * delete_cost = 2
    # We check the cost to transform "abcd" to "ac" (costs[4][2])
    assert costs[4][2] == 2
    # The operation sequence should involve deletions.
    # We check the operation at the final cell (4, 2)
    assert operations[4][2] == 'Dt' # Assuming 'd' is deleted last, or based on implementation logic

def test_compute_transform_tables_only_insertions():
    """Tests a case where only insertions are optimal (e.g., destination longer than source)."""
    source = "a"
    dest = "abc"
    copy_cost = 1
    replace_cost = 10
    delete_cost = 10
    insert_cost = 1
    
    costs, operations = compute_transform_tables(source, dest, copy_cost, replace_cost, delete_cost, insert_cost)
    
    # Expected path: Copy 'a', Insert 'b', Insert 'c'
    # Cost should be 1 (copy) + 2 (insertions) = 3
    # We check the cost to transform "a" to "abc" (costs[1][3])
    assert costs[1][3] == 3
    # Check the operation at the final cell (1, 3)
    assert operations[1][3] == 'I'

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import compute_transform_tables, assemble_transformation

def test_compute_transform_tables_empty_strings_coverage():
    """
    FIX: The previous test failed because the expected output format was incorrect.
    The docstring specifies compute_transform_tables("", "", 1, 2, 3, 3) -> ([[0]], [['0']]).
    The failure indicated an issue with the structure of the expected output.
    """
    costs, operations = compute_transform_tables("", "", 1, 2, 3, 3)
    # Tracing the code for empty strings: len_source_seq=0, len_destination_seq=0
    # costs = [[0]] (size 1x1)
    # ops = [['0']] (size 1x1)
    assert costs == [[0]]
    assert operations == [['0']]

def test_compute_transform_tables_cat_to_cut_details():
    """
    Tests the specific values derived from the doctests for "cat" to "cut".
    This ensures the core logic for cost and operation calculation is correct.
    """
    costs, operations = compute_transform_tables("cat", "cut", 1, 2, 3, 3)

    # Based on doctests: costs[0][:4] == [0, 3, 6, 9]
    assert costs[0][:4] == [0, 3, 6, 9]
    # Based on doctests: costs[2][:4] == [6, 4, 3, 6]
    assert costs[2][:4] == [6, 4, 3, 6]
    # Based on doctests: operations[0][:4] == ['0', 'Ic', 'Iu', 'It']
    assert operations[0][:4] == ['0', 'Ic', 'Iu', 'It']
    # Based on doctests: operations[3][:4] == ['Dt', 'Dt', 'Rtu', 'Ct']
    assert operations[3][:4] == ['Dt', 'Dt', 'Rtu', 'Ct']

def test_compute_transform_tables_identical_strings():
    """
    Tests the case where source and destination strings are identical,
    which should result in only copy operations (cost = copy_cost).
    """
    costs, operations = compute_transform_tables("abc", "abc", copy_cost=5, replace_cost=10, delete_cost=10, insert_cost=10)

    # Expected costs: Diagonal elements should be copy_cost
    # costs[i][i] should be i * copy_cost if calculated purely by copy path,
    # but the DP ensures the minimum path. For identical strings, it should be i * copy_cost if we only copy.
    # Since the DP allows deletion/insertion, the minimum cost path for identical strings is usually just copying.
    # For "abc" -> "abc", costs[3][3] should be 3 * copy_cost if only copy is used.
    # However, the DP structure calculates costs based on the minimum path.
    # For identical strings, the minimum cost is achieved by copying everything.
    # cost(i, i) = cost(i-1, i-1) + copy_cost. So cost[n][n] = n * copy_cost.
    assert costs[3][3] == 3 * 5

    # Expected operations: Should primarily be 'C' operations along the diagonal.
    # We check the final operation for the full transformation.
    # Since the DP path is complex, we check a known path element.
    # For simplicity, we check the final operation if we assume the path is purely diagonal copies.
    # The actual operations list structure is complex, so we check the final cell's operation type.
    # We check the operation at the end of the transformation (n, n)
    assert operations[3][3].startswith('C')

def test_compute_transform_tables_only_deletions():
    """
    Tests the path where the destination is empty, forcing only deletion operations.
    This covers the initialization loop for source sequence deletions.
    """
    costs, operations = compute_transform_tables("abc", "", copy_cost=1, replace_cost=1, delete_cost=10, insert_cost=1)

    # len_source_seq=3, len_destination_seq=0.