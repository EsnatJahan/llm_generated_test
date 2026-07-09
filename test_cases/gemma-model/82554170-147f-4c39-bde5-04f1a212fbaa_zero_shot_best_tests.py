from __future__ import annotations
import pytest
from queue import Queue
from source_module import Graph

def test_graph_initialization():
    """Test that a newly created Graph has an empty vertex dictionary."""
    g = Graph()
    assert g.vertices == {}

def test_add_edge_new_vertex():
    """Test adding an edge where the 'from_vertex' does not exist yet."""
    g = Graph()
    g.add_edge(5, 10)
    # Check if 5 is in vertices and points to [10]
    assert g.vertices == {5: [10]}

def test_add_edge_existing_vertex():
    """Test adding an edge where the 'from_vertex' already exists."""
    g = Graph()
    g.add_edge(0, 1)
    g.add_edge(0, 2)
    # Check if 0 points to [1, 2]
    assert g.vertices == {0: [1, 2]}

def test_add_edge_multiple_edges_to_same_vertex():
    """Test adding multiple edges from the same vertex to the same target vertex."""
    g = Graph()
    g.add_edge(1, 2)
    g.add_edge(1, 2)
    assert g.vertices == {1: [2, 2]}

def test_print_graph_empty():
    """Test printing the graph when it is empty."""
    g = Graph()
    # We capture stdout to check the printed output
    with pytest.capfd() as capfd:
        g.print_graph()
        # Should print nothing if vertices is empty
        assert capfd.read() == ""

def test_print_graph_single_edge():
    """Test printing the graph after adding a single edge (0 -> 1)."""
    g = Graph()
    g.add_edge(0, 1)
    
    expected_output = "0  :  1"
    with pytest.capfd() as capfd:
        g.print_graph()
        assert capfd.read() == expected_output

def test_print_graph_multiple_edges():
    """Test printing the graph after adding multiple edges."""
    g = Graph()
    g.add_edge(0, 1)
    g.add_edge(0, 2)
    g.add_edge(1, 3)
    
    # The order of vertices in the output depends on dict iteration order, 
    # but we check the structure.
    expected_output_parts = [
        "0  :  1 -> 2",
        "1  :  3"
    ]
    
    with pytest.capfd() as capfd:
        g.print_graph()
        output = capfd.read().strip()
        # Check if all expected parts are present (order might vary slightly based on Python version/dict implementation, 
        # but for simple keys 0, 1, it should be consistent)
        assert all(part in output for part in expected_output_parts)

def test_bfs_known_example():
    """Test BFS functionality using the complex example provided in the docstring."""
    g = Graph()
    g.add_edge(0, 1)
    g.add_edge(0, 1)
    g.add_edge(0, 2)
    g.add_edge(1, 2)
    g.add_edge(2, 0)
    g.add_edge(2, 3)
    g.add_edge(3, 3)
    
    result = g.bfs(2)
    assert sorted(list(result)) == [0, 1, 2, 3]

def test_bfs_disconnected_graph():
    """Test BFS on a graph with disconnected components."""
    g = Graph()
    # Component 1: 0 -> 1
    g.add_edge(0, 1)
    # Component 2: 2 -> 3
    g.add_edge(2, 3)
    
    # Start BFS from 0
    result_from_0 = g.bfs(0)
    assert sorted(list(result_from_0)) == [0, 1]

    # Start BFS from 2
    result_from_2 = g.bfs(2)
    assert sorted(list(result_from_2))