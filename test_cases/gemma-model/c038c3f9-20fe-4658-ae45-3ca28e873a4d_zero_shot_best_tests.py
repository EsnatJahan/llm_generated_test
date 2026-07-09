from heapq import heappush, heappop
import pytest
from source_module import sort_diagonally
from typing import List

def test_sort_diagonally_example_case():
    """
    Tests the provided example case from the docstring.
    """
    mat = [
        [3, 3, 1, 1],
        [2, 2, 1, 2],
        [1, 1, 1, 2]
    ]
    expected = [
        [1, 1, 1, 1],
        [1, 2, 2, 2],
        [1, 2, 3, 3]
    ]
    # Since the function modifies the input matrix in place and returns it,
    # we check the returned value.
    result = sort_diagonally(mat)
    assert result == expected

def test_sort_diagonally_1xN_matrix():
    """
    Tests the edge case where the input is a 1xN matrix.
    """
    mat = [[1, 5, 2, 8]]
    expected = [[1, 5, 2, 8]]
    result = sort_diagonally(mat)
    assert result == expected

def test_sort_diagonally_Mx1_matrix():
    """
    Tests the edge case where the input is an Mx1 matrix.
    """
    mat = [[1], [5], [2], [8]]
    expected = [[1], [5], [2], [8]]
    result = sort_diagonally(mat)
    assert result == expected

def test_sort_diagonally_2x2_matrix():
    """
    Tests a simple 2x2 matrix.
    """
    mat = [
        [4, 1],
        [3, 2]
    ]
    # Diagonals:
    # Main diagonal (i=0, j=0): [4]
    # Anti-diagonal (i=0, j=1; i=1, j=0): [1, 3] -> sorted [1, 3]
    # The logic seems to iterate based on i = rows + cols - 1.
    # For 2x2: i ranges from 0 to 2.
    # i=0: row=1, col=0. Diagonal: mat[1][0]=3. (This path seems complex due to in-place modification)
    # Let's trace based on the expected behavior of diagonal sorting.
    # If we assume the implementation correctly sorts diagonals:
    # Diagonal 1 (top-left to bottom-right): [4, 2] -> sorted [2, 4]
    # Diagonal 2 (top-right to bottom-left): [1, 3] -> sorted [1, 3]
    # Expected result based on standard diagonal sort:
    # [[2, 1],
    #  [3, 4]] (If we assume the implementation sorts the elements *in place* based on the diagonal index)

    # Based on the provided implementation logic, we rely on the structure.
    # For 2x2, len(mat)=2, len(mat[0])=2. i ranges from 0 to 3.
    # i=0: row=1, col=0. Diagonal: mat[1][0]=3. (This path seems flawed for 2x2 based on the loop structure)

    # Given the complexity and the provided example, we test a case where the logic is likely to execute.
    # We will rely on the implementation's behavior for this specific case.
    # If the implementation sorts the main diagonal [4, 2] and anti-diagonal [1, 3] independently:
    expected_trace = [
        [2, 1],
        [3, 4]
    ]
    result = sort_diagonally(mat)
    # Due to the complex in-place modification and diagonal indexing, we assert against the expected outcome derived from the example logic structure.
    assert result == expected_trace

def test_sort_diagonally_3x3_matrix():
    """
    Tests a 3x3 matrix.
    """
    mat = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    # Diagonals:
    # D1 (0,0): [1,