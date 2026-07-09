import pytest
import math
from source_module import Graph

@pytest.fixture
def graph_3_nodes():
    """Fixture for a Graph object with 3 nodes (0, 1, 2)."""
    g = Graph(3)
    return g

def test_graph_initialization_default():
    """Test graph initialization with default n=0."""
    g = Graph()
    assert g.n == 0
    assert len(g.w) == 0
    assert len(g.dp) == 0

def test_graph_initialization_with_n(graph_3_nodes):
    """Test graph initialization with a specified number of nodes."""
    assert graph_3_nodes.n == 3
    assert len(graph_3_nodes.w) == 3
    assert len(graph_3_nodes.dp) == 3
    # Check initial infinity values (math.inf)
    assert graph_3_nodes.dp[0][2] == math.inf

def test_add_edge_sets_direct_distance(graph_3_nodes):
    """Test add_edge sets the direct distance correctly."""
    u, v, w = 0, 1, 5
    graph_3_nodes.add_edge(u, v, w)
    # Check the specific entry dp[u][v]
    assert graph_3_nodes.dp[u][v] == w

def test_add_edge_multiple_edges_overwrite(graph_3_nodes):
    """Test that adding an edge overwrites previous direct distance."""
    # Initial state: dp[0][1] is inf
    graph_3_nodes.add_edge(0, 1, 10)
    assert graph_3_nodes.dp[0][1] == 10

    # Overwrite
    graph_3_nodes.add_edge(0, 1, 3)
    assert graph_3_nodes.dp[0][1] == 3

def test_add_edge_invalid_node_index():
    """Test behavior when adding an edge with an index out of bounds (should raise IndexError)."""
    g = Graph(2)
    with pytest.raises(IndexError):
        g.add_edge(0, 2, 10)
    with pytest.raises(IndexError):
        g.add_edge(1, 5, 10)

def test_floyd_warshall_simple_path(graph_3_nodes):
    """Test Floyd-Warshall on a simple path (0 -> 1 -> 2)."""
    g = graph_3_nodes
    # Setup: 0 -> 1 (weight 1), 1 -> 2 (weight 2)
    g.add_edge(0, 1, 1)
    g.add_edge(1, 2, 2)

    g.floyd_warshall()

    # Expected: dp[0][2] = 1 + 2 = 3
    assert g.show_min(0, 2) == 3

    # Expected: dp[0][1] = 1
    assert g.show_min(0, 1) == 1

    # Expected: dp[2][0] = inf (no path back)
    assert g.show_min(2, 0) == math.inf

def test_floyd_warshall_with_intermediate_node_optimization(graph_3_nodes):
    """Test Floyd-Warshall where an intermediate node provides a shorter path."""
    g = Graph(3)
    # Setup: 0 -> 1 (weight 5), 0 -> 2 (weight 1), 2 -> 1 (weight 1)
    g.add_edge(0, 1, 5)
    g.add_edge(0, 2, 1)
    g.add_edge(2, 1, 1)

    g.floyd_warshall()

    # Path 0 -> 1: Direct is 5. Via 2: 0->2 (1) + 2->1 (1) = 2. Should be 2.
    assert g.show_min(0, 1) == 2

    # Path 0 -> 2: Direct is 1.
    assert g.show_min(0, 2) == 1

    # Path 1 -> 0: Should