import pytest
import math
from source_module import Graph

@pytest.fixture
def graph_3_nodes():
    """Fixture for a Graph object with 3 nodes (0, 1, 2)."""
    return Graph(3)

def test_graph_initialization_default():
    """Test initialization with default n=0."""
    g = Graph()
    assert g.n == 0
    assert len(g.w) == 0
    assert len(g.dp) == 0

def test_graph_initialization_with_n():
    """Test initialization with a specific number of nodes n."""
    g = Graph(5)
    assert g.n == 5
    assert len(g.w) == 5
    assert len(g.dp) == 5
    # Check initial infinity values (using math.inf)
    assert g.dp[0][4] == math.inf

def test_add_edge_sets_dp_value():
    """Test add_edge correctly sets the direct distance in dp matrix."""
    g = Graph(3)
    g.add_edge(0, 1, 5)
    assert g.dp[0][1] == 5
    # Check that other initial distances remain infinity
    assert g.dp[0][2] == math.inf
    assert g.dp[2][0] == math.inf

def test_add_edge_multiple_edges_overwrite():
    """Test that adding an edge overwrites previous direct distance."""
    g = Graph(2)
    g.add_edge(0, 1, 10)
    assert g.dp[0][1] == 10
    g.add_edge(0, 1, 3)
    assert g.dp[0][1] == 3

def test_add_edge_invalid_node_index():
    """Test behavior when adding an edge with an index out of bounds (should raise IndexError)."""
    g = Graph(2)
    with pytest.raises(IndexError):
        g.add_edge(0, 2, 1)
    with pytest.raises(IndexError):
        g.add_edge(1, 5, 1)

def test_floyd_warshall_simple_path():
    """Test Floyd-Warshall on a simple path (0 -> 1 -> 2)."""
    g = Graph(3)
    g.add_edge(0, 1, 1)
    g.add_edge(1, 2, 2)
    g.floyd_warshall()

    # Expected: dp[0][2] = 1 + 2 = 3
    assert g.show_min(0, 2) == 3
    # Expected: dp[0][1] = 1
    assert g.show_min(0, 1) == 1
    # Expected: dp[2][0] = inf (no path back)
    assert g.show_min(2, 0) == math.inf

def test_floyd_warshall_known_case_1():
    """Test Floyd-Warshall based on known correct values (0->1, 1->2)."""
    g = Graph(3)
    g.add_edge(0, 1, 1)
    g.add_edge(1, 2, 2)
    g.floyd_warshall()
    assert g.show_min(0, 2) == 3
    assert g.show_min(2, 0) == math.inf

def test_floyd_warshall_known_case_2():
    """Test Floyd-Warshall based on known correct values (0->1, 1->2)."""
    g = Graph(3)
    g.add_edge(0, 1, 3)
    g.add_edge(1, 2, 4)
    g.floyd_warshall()
    assert g.show_min(0, 2) == 7
    assert g.show_min(1, 0) == math.inf

def test_floyd_warshall_with_self_loops_and_multiple_paths():
    """Test Floyd-Warshall with multiple paths and self-loops."""
    g = Graph(3)
    g.add_edge(0, 1, 1)