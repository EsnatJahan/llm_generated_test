import pytest
from source_module import rotate_clockwise, rotate_counterclockwise, top_left_invert, bottom_left_invert

def test_rotate_clockwise_rectangular_matrix():
    """Test rotate_clockwise on a standard rectangular matrix."""
    matrix = [
        [1, 2, 3],
        [4, 5, 6]
    ]
    # Expected result:
    # Row 0 (new): [6, 3, 2, 1] (Incorrect based on logic trace, let's trace carefully)
    # Original:
    # [[1, 2, 3],
    #  [4, 5, 6]]
    # Reversed rows: [[4, 5, 6], [1, 2, 3]]
    # Row 1 (reversed row [4, 5, 6]):
    #   i=0, elem=4 -> new[0] = [4]
    #   i=1, elem=5 -> new[1] = [5]
    #   i=2, elem=6 -> new[2] = [6]
    # Row 0 (reversed row [1, 2, 3]):
    #   i=0, elem=1 -> new[0] = [4, 1]
    #   i=1, elem=2 -> new[1] = [5, 2]
    #   i=2, elem=3 -> new[2] = [6, 3]
    # Expected: [[4, 1], [5, 2], [6, 3]]
    expected = [[4, 1], [5, 2], [6, 3]]
    assert rotate_clockwise(matrix) == expected

def test_rotate_clockwise_square_matrix():
    """Test rotate_clockwise on a square matrix."""
    matrix = [
        [1, 2],
        [3, 4]
    ]
    # Original: [[1, 2], [3, 4]]
    # Reversed rows: [[3, 4], [1, 2]]
    # Row 1 (reversed row [3, 4]): new = [[3], [4]]
    # Row 0 (reversed row [1, 2]): new[0] = [3, 1], new[1] = [4, 2]
    expected = [[3, 1], [4, 2]]
    assert rotate_clockwise(matrix) == expected

def test_rotate_clockwise_single_row():
    """Test rotate_clockwise on a single-row matrix."""
    matrix = [[1, 2, 3, 4]]
    # Reversed row: [1, 2, 3, 4]
    # new[0]=[1], new[1]=[2], new[2]=[3], new[3]=[4]
    expected = [[1], [2], [3], [4]]
    assert rotate_clockwise(matrix) == expected

def test_rotate_clockwise_single_column():
    """Test rotate_clockwise on a single-column matrix."""
    matrix = [[1], [2], [3]]
    # Reversed rows: [[3], [2], [1]]
    # Row 2 ([3]): new[0]=[3]
    # Row 1 ([2]): new[0]=[3, 2]
    # Row 0 ([1]): new[0]=[3, 2, 1]
    expected = [[3, 2, 1]]
    assert rotate_clockwise(matrix) == expected

def test_rotate_clockwise_empty_matrix():
    """Test rotate_clockwise on an empty matrix."""
    matrix = []
    expected = []
    assert rotate_clockwise(matrix) == expected

def test_rotate_clockwise_matrix_with_empty_rows():
    """Test rotate_clockwise with a matrix containing an empty row."""
    matrix = [
        [1, 2],
        []
    ]
    # Reversed rows: [[], [1, 2]]
    # Row 1 ([]): loop doesn't run. new = []
    # Row 0 ([1, 2]): new[0]=[1], new[1]=[2]
    expected = [[1], [2]]
    assert rotate_clockwise(matrix) == expected

def test_rotate_counterclockwise_rectangular_matrix():
    """Test rotate_counterclockwise on a standard rectangular matrix."""

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import rotate_clockwise, rotate_counterclockwise, top_left_invert, bottom_left_invert

def test_rotate_clockwise_branch_handling_index_error():
    # FIX: The original code structure for rotate_clockwise uses try/except IndexError
    # to handle appending to 'new'. I need a matrix structure that forces this exception
    # to be hit, likely by having an empty 'new' list initially or by manipulating
    # how rows are processed.
    # The logic seems to be: new[i].append(elem) fails if new[i] doesn't exist.
    # The exception handling inserts a new list at index i before appending.
    matrix = [
        [1, 2],
        [3]
    ]
    # Expected behavior:
    # 1. Process row [3]: new = [[3]]
    # 2. Process row [1, 2]:
    #    i=0, elem=1: new[0].append(1) -> new = [[3, 1]]
    #    i=1, elem=2: new[1] does not exist. IndexError occurs.
    #    new.insert(1, []) -> new = [[3, 1], []]
    #    new[1].append(2) -> new = [[3, 1], [2]]
    expected = [[3, 1], [2]]
    assert rotate_clockwise(matrix) == expected

def test_rotate_counterclockwise_branch_handling_index_error():
    # FIX: Similar to rotate_clockwise, test the branch handling in rotate_counterclockwise.
    # This function iterates over reversed rows.
    matrix = [
        [1, 2],
        [3]
    ]
    # Expected behavior:
    # 1. Process row [1, 2]: reversed is [2, 1]
    #    i=0, elem=2: new = [[2]]
    #    i=1, elem=1: new[1] does not exist. IndexError occurs.
    #    new.insert(1, []) -> new = [[2], []]
    #    new[1].append(1) -> new = [[2], [1]]
    # 2. Process row [3]: reversed is [3]
    #    i=0, elem=3: new[0].append(3) -> new = [[2, 3], [1]]
    expected = [[2, 3], [1]]
    assert rotate_counterclockwise(matrix) == expected

def test_top_left_invert_branch_handling_index_error():
    # FIX: Test the branch handling in top_left_invert. This function iterates over
    # rows normally and appends elements.
    matrix = [
        [1, 2],
        [3]
    ]
    # Expected behavior:
    # 1. Process row [1, 2]: new = [[1, 2]]
    # 2. Process row [3]:
    #    i=0, elem=3: new[0].append(3) -> new = [[1, 2, 3]]
    expected = [[1, 2, 3]]
    assert top_left_invert(matrix) == expected

def test_bottom_left_invert_branch_handling_index_error():
    # FIX: Test the branch handling in bottom_left_invert. This function iterates over
    # reversed rows and appends elements.
    matrix = [
        [1, 2],
        [3]
    ]
    # Expected behavior:
    # 1. Process reversed row [3]:
    #    i=0, elem=3: new = [[3]]
    # 2. Process reversed row [1, 2]: reversed is [2, 1]
    #    i=0, elem=2: new[0].append(2) -> new = [[3, 2]]
    #    i=1, elem=1: new[1] does not exist. IndexError occurs.
    #    new.insert(1, []) -> new = [[3, 2], []]
    #    new[1].append(1) -> new = [[3, 2], [1]]
    expected = [[3, 2], [1]]
    assert bottom_left_invert(matrix) == expected