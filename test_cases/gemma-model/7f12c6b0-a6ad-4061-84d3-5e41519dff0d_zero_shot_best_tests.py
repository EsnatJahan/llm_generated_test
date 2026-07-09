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
        [1, 1, 0],
        [1, 0, 1],
        [0, 1, 1]
    ]
    return graph

class TestMatrixInit:
    """Tests for the Matrix class initialization."""

    def test_initialization_success(self, simple_graph):
        """Tests successful initialization of the Matrix object."""
        matrix = Matrix(row=3, col=3, graph=simple_graph)
        assert matrix.ROW == 3
        assert matrix.COL == 3
        assert matrix.graph == simple_graph

    def test_initialization_different_dimensions(self):
        """Tests initialization with different row and column counts."""
        graph = [[1, 0], [0, 1]]
        matrix = Matrix(row=2, col=2, graph=graph)
        assert matrix.ROW == 2
        assert matrix.COL == 2
        assert matrix.graph == graph

class TestMatrixIsSafe:
    """Tests for the is_safe method."""

    def test_is_safe_valid_unvisited_graph(self, simple_graph):
        """Tests is_safe when coordinates are within bounds, unvisited, and graph[i][j] is 1."""
        matrix = Matrix(row=3, col=3, graph=simple_graph)
        visited = [[False for _ in range(3)] for _ in range(3)]
        
        # Test a valid, unvisited, traversable cell (0, 0)
        assert matrix.is_safe(0, 0, visited) is True

    def test_is_safe_out_of_bounds_row(self, simple_graph):
        """Tests is_safe when row index is out of bounds (too high)."""
        matrix = Matrix(row=3, col=3, graph=simple_graph)
        visited = [[False for _ in range(3)] for _ in range(3)]
        
        # Test row index 3 (out of bounds for rows 0, 1, 2)
        assert matrix.is_safe(3, 1, visited) is False

    def test_is_safe_out_of_bounds_col(self, simple_graph):
        """Tests is_safe when column index is out of bounds (too low)."""
        matrix = Matrix(row=3, col=3, graph=simple_graph)
        visited = [[False for _ in range(3)] for _ in range(3)]
        
        # Test column index -1 (out of bounds)
        assert matrix.is_safe(1, -1, visited) is False

    def test_is_safe_already_visited(self, simple_graph):
        """Tests is_safe when the cell has already been visited."""
        matrix = Matrix(row=3, col=3, graph=simple_graph)
        visited = [[False for _ in range(3)] for _ in range(3)]
        visited[1][1] = True  # Mark center as visited
        
        # Test the visited cell
        assert matrix.is_safe(1, 1, visited) is False

    def test_is_safe_blocked_cell(self, sparse_graph):
        """Tests is_safe when graph[i][j] is 0 (blocked)."""
        matrix = Matrix(row=3, col=3, graph=sparse_graph)
        visited = [[False for _ in range(3)] for _ in range(3)]
        
        # Test a blocked cell (0, 2)
        assert matrix.is_safe(0, 2, visited) is False

    def test_is_safe_out_of_bounds_and_blocked(self, sparse_graph):
        """Tests is_safe when out of bounds and blocked."""
        matrix = Matrix(row=3, col=3, graph=sparse_graph)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import Matrix

class TestMatrix:
    """Tests for the Matrix class methods."""

    def test_initialization_success(self):
        """Test successful initialization of the Matrix object."""
        graph = [[0, 1], [1, 0]]
        matrix = Matrix(2, 2, graph)
        assert matrix.ROW == 2
        assert matrix.COL == 2
        assert matrix.graph == graph

    def test_initialization_different_dimensions(self):
        """Test initialization with different row and column dimensions."""
        graph = [[0, 1, 0], [1, 0, 1]]
        matrix = Matrix(2, 3, graph)
        assert matrix.ROW == 2
        assert matrix.COL == 3
        assert matrix.graph == graph

    def test_is_safe_valid_unvisited_graph(self):
        """Test is_safe when coordinates are valid, unvisited, and graph[i][j] is True."""
        # FIX: This test was previously failing, ensuring the core logic for a valid cell works.
        graph = [[0, 1], [1, 0]]
        matrix = Matrix(2, 2, graph)
        visited = [[False, False], [False, False]]
        assert matrix.is_safe(0, 1, visited) is True

    def test_is_safe_out_of_bounds_row(self):
        """Test is_safe when the row index is out of bounds (too large)."""
        # FIX: Testing boundary condition for row index.
        graph = [[0, 1], [1, 0]]
        matrix = Matrix(2, 2, graph)
        visited = [[False, False], [False, False]]
        assert matrix.is_safe(2, 0, visited) is False

    def test_is_safe_out_of_bounds_col(self):
        """Test is_safe when the column index is out of bounds (too large)."""
        # FIX: Testing boundary condition for column index.
        graph = [[0, 1], [1, 0]]
        matrix = Matrix(2, 2, graph)
        visited = [[False, False], [False, False]]
        assert matrix.is_safe(0, 2, visited) is False

    def test_is_safe_already_visited(self):
        """Test is_safe when the cell has already been visited."""
        # FIX: Ensuring the 'not visited[i][j]' check works correctly.
        graph = [[1, 1], [1, 1]]
        matrix = Matrix(2, 2, graph)
        visited = [[False, True], [False, False]]
        assert matrix.is_safe(0, 1, visited) is False

    def test_is_safe_blocked_cell(self):
        """Test is_safe when the cell is out of bounds or graph[i][j] is 0 (blocked)."""
        # FIX: Testing the condition where self.graph[i][j] is False.
        graph = [[0, 1], [1, 0]]
        matrix = Matrix(2, 2, graph)
        visited = [[False, False], [False, False]]
        # Test blocked cell (0, 0)
        assert matrix.is_safe(0, 0, visited) is False
        # Test blocked cell (1, 1)
        assert matrix.is_safe(1, 1, visited) is False

    # --- Tests for diffs (Recursive traversal) ---

    def test_diffs_traversal_simple_island(self):
        """Test diffs function on a simple 1x1 island."""
        # FIX: Testing the base case where only the starting cell is valid.
        graph = [[1]]
        matrix = Matrix(1, 1, graph)
        visited = [[False]]
        # Since diffs modifies visited in place, we check if it completes without error.
        # We cannot easily assert the final state of visited here without modifying the class,
        # so we rely on count_islands to verify the traversal logic.
        matrix.diffs(0, 0, visited)
        assert visited[0][0] is True