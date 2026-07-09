from __future__ import annotations
from queue import Queue
import pytest
from source_module import Graph

def test_graph_initialization():
    """Test that a new Graph object initializes with an empty vertex dictionary."""
    g = Graph()
    assert g.vertices == {}

def test_add_edge_new_vertex():
    """Test adding an edge where the 'from_vertex' does not exist yet."""
    g = Graph()
    g.add_edge(5, 10)
    # Check if 5 exists and points to [10]
    assert g.vertices == {5: [10]}

def test_add_edge_existing_vertex_new_connection():
    """Test adding an edge where the 'from_vertex' already exists."""
    g = Graph()
    g.add_edge(0, 1)
    g.add_edge(0, 2)
    # Check if 0 points to [1, 2]
    assert g.vertices == {0: [1, 2]}

def test_add_edge_self_loop():
    """Test adding an edge from a vertex to itself."""
    g = Graph()
    g.add_edge(1, 1)
    assert g.vertices == {1: [1]}

def test_print_graph_empty():
    """Test printing the graph when it is empty."""
    g = Graph()
    # We capture stdout to check the printed output
    with pytest.capfd() as capfd:
        g.print_graph()
        # An empty graph should print nothing or just the loop structure without outputting anything meaningful
        # Based on the implementation, it iterates over self.vertices, which is empty.
        assert capfd.readouterr().out == ""

def test_print_graph_single_edge():
    """Test printing the graph after adding a single edge (0 -> 1)."""
    g = Graph()
    g.add_edge(0, 1)
    
    expected_output = "0  :  1"
    with pytest.capfd() as capfd:
        g.print_graph()
        assert capfd.readouterr().out == expected_output

def test_print_graph_multiple_edges():
    """Test printing the graph after adding multiple edges."""
    g = Graph()
    g.add_edge(0, 1)
    g.add_edge(0, 2)
    g.add_edge(1, 3)
    
    # The order of vertices in the dictionary iteration might vary, but the content should be correct.
    # We check the structure based on the known behavior for the vertices present.
    
    # Since dict iteration order is insertion order (Python 3.7+), we expect 0 then 1 then 2.
    expected_output = "0  :  1 -> 2\n1  :  3"
    with pytest.capfd() as capfd:
        g.print_graph()
        # We check if the output contains the expected lines, regardless of exact dictionary order if possible,
        # but relying on insertion order for simplicity here based on standard dict behavior.
        output = capfd.readouterr().out
        assert "0  :  1 -> 2" in output
        assert "1  :  3" in output


def test_bfs_known_case():
    """Test BFS functionality using the complex graph structure provided in the documentation."""
    g = Graph()
    g.add_edge(0, 1)
    g.add_edge(0, 1)  # Duplicate edge, handled by list append
    g.add_edge(0, 2)
    g.add_edge(1, 2)
    g.add_edge(2, 0)
    g.add_edge(2, 3)
    g.add_edge(3, 3)
    
    # Expected result: sorted(g.bfs(2)) == [0, 1, 2, 3]
    result = g.bfs(2)
    assert sorted(list(result)) == [0, 1, 2, 3]

def test_bfs_starting_at_isolated_node():
    """Test BFS starting from a vertex that has no outgoing edges."""
    g = Graph()
    g.add_edge(1, 2)
    g.add_edge(3, 3)
    
    # Start at 1. Should only visit 1 and