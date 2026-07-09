from typing import TypeVar
from __future__ import annotations
from pprint import pformat
import pytest
from source_module import GraphAdjacencyList

class TestGraphAdjacencyListInit:
    """Tests the __init__ method for both directed and undirected graphs."""

    def test_init_directed_default(self):
        """Tests initialization with default directed=True."""
        graph = GraphAdjacencyList()
        assert graph.directed is True
        assert graph.adj_list == {}

    def test_init_undirected(self):
        """Tests initialization with directed=False."""
        graph = GraphAdjacencyList(directed=False)
        assert graph.directed is False
        assert graph.adj_list == {}

class TestGraphAdjacencyListDirected:
    """Tests the behavior of GraphAdjacencyList for directed graphs."""

    def test_add_edge_new_vertices(self):
        """Tests adding an edge between two non-existent vertices in a directed graph."""
        graph = GraphAdjacencyList()
        graph.add_edge(0, 1)
        # Expected: {0: [1], 1: []} based on documentation trace
        assert graph.adj_list == {0: [1], 1: []}

    def test_add_edge_existing_source_new_dest(self):
        """Tests adding an edge from an existing vertex to a new vertex."""
        graph = GraphAdjacencyList()
        graph.add_edge(0, 1)  # {0: [1], 1: []}
        graph.add_edge(0, 2)  # Should result in {0: [1, 2], 1: [], 2: []}
        assert graph.adj_list == {0: [1, 2], 1: [], 2: []}

    def test_add_edge_new_source_existing_dest(self):
        """Tests adding an edge from a new vertex to an existing vertex."""
        graph = GraphAdjacencyList()
        graph.add_edge(1, 0)  # {1: [0], 0: []}
        graph.add_edge(2, 0)  # Should result in {1: [0], 0: [2], 2: []}
        assert graph.adj_list == {1: [0], 0: [2], 2: []}

    def test_add_edge_both_exist(self):
        """Tests adding an edge between two existing vertices in a directed graph."""
        graph = GraphAdjacencyList()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        # Expected: {0: [1], 1: [2], 2: []}
        assert graph.adj_list == {0: [1], 1: [2], 2: []}

    def test_add_edge_self_loop(self):
        """Tests adding a self-loop in a directed graph."""
        graph = GraphAdjacencyList()
        graph.add_edge(5, 5)
        # Expected: {5: [5]}
        assert graph.adj_list == {5: [5]}

    def test_repr_directed_graph(self):
        """Tests the __repr__ method for a directed graph."""
        graph = GraphAdjacencyList()
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        expected_repr = "{0: [1], 1: [2], 2: []}"
        assert repr(graph) == expected_repr

class TestGraphAdjacencyListUndirected:
    """Tests the behavior of GraphAdjacencyList for undirected graphs."""

    def test_init_undirected(self):
        """Tests initialization with directed=False."""
        graph = GraphAdjacencyList(directed=False)
        assert graph.directed is False
        assert graph.adj_list == {}

    def test_add_edge_initial_connection(self):
        """Tests adding the first edge in an undirected graph."""
        graph = GraphAdjacencyList(directed=False)
        graph.add_edge(0, 1)
        # Expected: {0: [1], 1: [0]} based on documentation trace
        assert graph.adj_list == {0: [1], 1: [0]}

# --- New tests from Iteration 2 ---
from unittest.mock import call
from typing import TypeVar
from __future__ import annotations
from pprint import pformat
import pytest
from unittest.mock import MagicMock
from source_module import GraphAdjacencyList

def test_graph_adjacency_list_add_edge_undirected_both_exist():
    """
    Test case derived from docstring: Undirected graph where both vertices already exist.
    Expected behavior: Both adjacency lists should be updated symmetrically.
    """
    u_graph = GraphAdjacencyList(directed=False)
    u_graph.add_edge(0, 1)
    # Expected: {0: [1], 1: [0]}
    assert u_graph.adj_list == {0: [1], 1: [0]}

def test_graph_adjacency_list_add_edge_undirected_new_vertices():
    """
    Test case derived from docstring: Undirected graph where both vertices are new.
    Expected behavior: Both vertices are created, and edges are added symmetrically.
    """
    u_graph = GraphAdjacencyList(directed=False)
    u_graph.add_edge(0, 1)
    # Expected: {0: [1], 1: [0]}
    assert u_graph.adj_list == {0: [1], 1: [0]}

def test_graph_adjacency_list_add_edge_undirected_only_source_exists():
    """
    Test case covering the branch where only the source vertex exists.
    Expected behavior: Edge added from source to destination, and destination vertex is created
    with source as its only neighbor.
    """
    u_graph = GraphAdjacencyList(directed=False)
    u_graph.add_edge(0, 1)  # {0: [1], 1: [0]}
    
    # Now add edge (0, 2). 0 exists, 2 does not.
    u_graph.add_edge(0, 2)
    # Expected: 0 -> [1, 2], 1 -> [0], 2 -> [0]
    assert u_graph.adj_list == {0: [1, 2], 1: [0], 2: [0]}

def test_graph_adjacency_list_add_edge_undirected_only_dest_exists():
    """
    Test case covering the branch where only the destination vertex exists.
    Expected behavior: Edge added from destination to source, and source vertex is created
    with destination as its only neighbor.
    """
    u_graph = GraphAdjacencyList(directed=False)
    u_graph.add_edge(1, 0)  # {1: [0], 0: [1]}
    
    # Now add edge (2, 0). 0 exists, 2 does not. (This tests the 'elif destination_vertex in self.adj_list:' branch)
    # Wait, the logic checks if destination_vertex is in adj_list.
    # If we call add_edge(2, 0): source=2 (new), dest=0 (exists).
    u_graph.add_edge(2, 0)
    # Expected: 1 -> [0], 0 -> [1, 2], 2 -> [0]
    assert u_graph.adj_list == {1: [0], 0: [1, 2], 2: [0]}


def test_graph_adjacency_list_add_edge_directed_both_exist():
    """
    Test case derived from docstring: Directed graph where both vertices already exist.
    Expected behavior: Destination vertex is added to the source vertex's list.
    """
    d_graph = GraphAdjacencyList(directed=True)
    d_graph.add_edge(0, 1)
    # Expected: {0: [1], 1: []}
    assert d_graph.adj_list == {0: [1], 1: []}

def test_graph_adjacency_list_add_edge_directed_existing_source_new_dest():
    """
    Test case derived from docstring: Directed graph where source exists, destination is new.
    Expected behavior: Destination vertex is created with an empty list, and the edge is added.
    (Covers elif source_vertex in self.adj_list: branch)
    """
    d_graph = GraphAdjacencyList(directed=True)
    d_graph.add_edge(0, 1)  # {0: [1],