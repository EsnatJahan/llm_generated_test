import pytest
from source_module import Matrix

@pytest.fixture
def simple_graph():
    """Fixture for a simple 3x3 graph where all cells are traversable (1)."""
    graph = [
        [1, 1, 1],
        [1, 1, 1],
        [1, 1, 1]
    ]
    return graph

@pytest.fixture
def sparse_graph():
    """Fixture for a 3x3 graph with some blocked cells (0)."""
    graph = [
        [1, 0, 1],
        [1, 1, 1],
        [1, 1, 0]
    ]
    return graph

def test_matrix_initialization(simple_graph):
    """Test the initialization of the Matrix class."""
    rows = 3
    cols = 3
    matrix = Matrix(rows, cols, simple_graph)
    assert matrix.ROW == rows
    assert matrix.COL == cols
    assert matrix.graph == simple_graph

def test_is_safe_valid_cell(simple_graph):
    """Test is_safe when checking a valid, unvisited, traversable cell."""
    matrix = Matrix(3, 3, simple_graph)
    visited = [[False for _ in range(3)] for _ in range(3)]
    # Check center cell (1, 1)
    assert matrix.is_safe(1, 1, visited) is True

def test_is_safe_out_of_bounds(simple_graph):
    """Test is_safe when checking coordinates outside the matrix boundaries."""
    matrix = Matrix(3, 3, simple_graph)
    visited = [[False for _ in range(3)] for _ in range(3)]
    # Check row out of bounds
    assert matrix.is_safe(3, 1, visited) is False
    # Check col out of bounds
    assert matrix.is_safe(1, 3, visited) is False
    # Check negative index
    assert matrix.is_safe(-1, 1, visited) is False

def test_is_safe_already_visited(simple_graph):
    """Test is_safe when checking an already visited cell."""
    matrix = Matrix(3, 3, simple_graph)
    visited = [[False for _ in range(3)] for _ in range(3)]
    visited[1][1] = True
    # Check center cell (1, 1) which is now visited
    assert matrix.is_safe(1, 1, visited) is False

def test_is_safe_blocked_cell(sparse_graph):
    """Test is_safe when checking a cell that is blocked (graph value is 0)."""
    matrix = Matrix(3, 3, sparse_graph)
    visited = [[False for _ in range(3)] for _ in range(3)]
    # Check cell (0, 1) which is 0 in sparse_graph
    assert matrix.is_safe(0, 1, visited) is False

def test_diffs_initial_visit(simple_graph):
    """Test diffs function correctly marks the starting cell as visited."""
    matrix = Matrix(3, 3, simple_graph)
    visited = [[False for _ in range(3)] for _ in range(3)]
    
    # Start at (1, 1)
    matrix.diffs(1, 1, visited)
    
    # Check if the starting cell is marked visited
    assert visited[1][1] is True
    
    # Check if neighbors are marked visited (8 neighbors)
    # Neighbors of (1, 1) are all valid and traversable in simple_graph
    assert visited[0][0] is True
    assert visited[0][1] is True
    assert visited[0][2] is True
    assert visited[1][0] is True
    assert visited[1][2] is True
    assert visited[2][0] is True
    assert visited[2][1] is True
    assert visited[2][2] is True

def test_diffs_boundary_case(simple_graph):
    """Test diffs function when starting near a boundary."""
    matrix = Matrix(3, 3, simple_graph)
    visited = [[False for _ in range(3)] for _ in range(3)]
    
    # Start at corner (0, 0)
    matrix

# --- New tests from Iteration 2 ---
from unittest.mock import call
import pytest
from unittest.mock import MagicMock
from source_module import Matrix

class TestMatrix:
    """Tests for the Matrix class methods."""

    def test_matrix_initialization(self):
        """Tests the __init__ method to ensure attributes are set correctly."""
        graph = [[0, 1], [1, 0]]
        matrix = Matrix(row=2, col=2, graph=graph)
        assert matrix.ROW == 2
        assert matrix.COL == 2
        assert matrix.graph == graph

    def test_is_safe_valid_cell(self):
        """Tests is_safe when the cell is within bounds, not visited, and graph[i][j] is True."""
        # FIX: This test was previously passing, but we ensure the logic for a valid cell is sound.
        matrix = Matrix(row=3, col=3, graph=[[1, 0, 0], [0, 1, 0], [0, 0, 1]])
        visited = [[False] * 3 for _ in range(3)]
        assert matrix.is_safe(0, 0, visited) is True

    def test_is_safe_out_of_bounds(self):
        """Tests is_safe when coordinates are outside the matrix boundaries."""
        # FIX: This test was previously passing, ensuring boundary checks work correctly.
        matrix = Matrix(row=2, col=2, graph=[[1, 0], [0, 1]])
        visited = [[False] * 2 for _ in range(2)]
        assert matrix.is_safe(2, 0, visited) is False  # Row out of bounds
        assert matrix.is_safe(-1, 0, visited) is False # Row out of bounds
        assert matrix.is_safe(0, 2, visited) is False  # Col out of bounds

    def test_is_safe_already_visited(self):
        """Tests is_safe when the cell has already been visited."""
        # FIX: This test was previously passing, ensuring the visited check works.
        matrix = Matrix(row=2, col=2, graph=[[1, 1], [1, 1]])
        visited = [[False] * 2 for _ in range(2)]
        visited[0][0] = True
        assert matrix.is_safe(0, 0, visited) is False

    def test_is_safe_blocked_cell(self):
        """Tests is_safe when the cell is within bounds and not visited, but graph[i][j] is False (blocked)."""
        # FIX: This test was previously failing. We ensure that if graph[i][j] is 0, is_safe returns False.
        matrix = Matrix(row=2, col=2, graph=[[1, 0], [1, 1]])
        visited = [[False] * 2 for _ in range(2)]
        # Cell (0, 1) has graph value 0
        assert matrix.is_safe(0, 1, visited) is False

    def test_diffs_initial_visit(self):
        """Tests diffs when starting the traversal from a cell, ensuring the starting cell is marked visited."""
        # FIX: This test was previously passing, ensuring the initial visit logic in diffs works.
        matrix = Matrix(row=3, col=3, graph=[[1, 1, 1], [1, 1, 1], [1, 1, 1]])
        visited = [[False] * 3 for _ in range(3)]
        
        # We check if the initial call to diffs correctly sets visited[i][j] = True
        matrix.diffs(1, 1, visited)
        assert visited[1][1] is True

    def test_diffs_boundary_case(self):
        """Tests diffs when starting near the boundary, ensuring safe checks handle edges correctly."""
        # FIX: This test was previously passing, ensuring boundary checks within diffs are robust.
        matrix = Matrix(row=3, col=3, graph=[[1] * 3 for _ in range(3)])
        visited = [[False] * 3 for _ in range(3)]
        
        # Start at (0, 0)
        matrix.diffs(0, 0, visited)
        
        # Since all cells are connected and graph[i][j] is 1 everywhere, all 9 cells should