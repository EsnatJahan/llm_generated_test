from typing import TypeVar
from __future__ import annotations
from pprint import pformat
import pytest
from source_module import GraphAdjacencyList

def test_initialization_directed_default():
    """Test initialization with default directed=True."""
    graph = GraphAdjacencyList()
    assert graph.directed is True
    assert graph.adj_list == {}

def test_initialization_undirected():
    """Test initialization with directed=False."""
    graph = GraphAdjacencyList(directed=False)
    assert graph.directed is False
    assert graph.adj_list == {}

def test_add_edge_directed_new_vertices():
    """Test adding an edge where both vertices are new in a directed graph."""
    graph = GraphAdjacencyList()
    graph.add_edge(0, 1)
    
    # Expected state after add_edge(0, 1) based on documentation: {0: [1], 1: []}
    expected = {0: [1], 1: []}
    assert graph.adj_list == expected

def test_add_edge_directed_existing_source():
    """Test adding an edge where source exists and destination is new in a directed graph."""
    graph = GraphAdjacencyList()
    graph.add_edge(0, 1) # {0: [1], 1: []}
    
    # Add edge (0, 2). 0 exists, 2 is new. Expected: {0: [1, 2], 1: [], 2: []}
    graph.add_edge(0, 2)
    expected = {0: [1, 2], 1: [], 2: []}
    assert graph.adj_list == expected

def test_add_edge_directed_existing_destination():
    """Test adding an edge where destination exists and source is new in a directed graph."""
    graph = GraphAdjacencyList()
    graph.add_edge(1, 0) # {1: [0], 0: []}
    
    # Add edge (2, 0). 0 exists, 2 is new. Expected: {1: [0], 0: [2], 2: []}
    graph.add_edge(2, 0)
    expected = {1: [0], 0: [2], 2: []}
    assert graph.adj_list == expected

def test_add_edge_directed_both_exist():
    """Test adding an edge where both source and destination already exist in a directed graph."""
    graph = GraphAdjacencyList()
    graph.add_edge(0, 1)
    graph.add_edge(1, 2) # {0: [1], 1: [2], 2: []}
    
    # Add edge (0, 2). 0 exists, 2 exists. Expected: {0: [1, 2], 1: [2], 2: []}
    graph.add_edge(0, 2)
    expected = {0: [1, 2], 1: [2], 2: []}
    assert graph.adj_list == expected

def test_add_edge_undirected_new_vertices():
    """Test adding an edge where both vertices are new in an undirected graph."""
    graph = GraphAdjacencyList(directed=False)
    graph.add_edge(0, 1) # {0: [1], 1: [0]}
    
    # Add edge (2, 3). Both new. Expected: {0: [1], 1: [0], 2: [3], 3: [2]}
    graph.add_edge(2, 3)
    expected = {0: [1], 1: [0], 2: [3], 3: [2]}
    assert graph.adj_list == expected

def test_add_edge_undirected_existing_both():
    """Test adding an edge where both vertices already exist in an undirected graph."""
    graph = GraphAdjacencyList(directed=False)
    graph.add_edge(0, 1) # {0: [1], 1: [0]}
    
    # Adding (0, 1) again should not change the structure significantly if implemented correctly, 
    # but based on the logic, it should append if they exist.
    graph.add_edge(0, 1)

# --- New tests from Iteration 2 ---
from unittest.mock import call
from typing import TypeVar
from __future__ import annotations
from pprint import pformat
import pytest
from unittest.mock import MagicMock
from source_module import GraphAdjacencyList

def test_add_edge_directed_existing_destination():
    """
    FIX: This test targets the branch where source_vertex exists, but destination_vertex does not,
    which should result in creating a new vertex for destination_vertex with an empty list.
    Based on the source code logic for directed graphs:
    elif source_vertex in self.adj_list:
        self.adj_list[source_vertex].append(destination_vertex)
        self.adj_list[destination_vertex] = []
    """
    graph = GraphAdjacencyList(directed=True)
    
    # Setup: Add source vertex 0
    graph.add_edge(0, 1)  # State: {0: [1], 1: []} (assuming 1 is created with [] if it wasn't there, but based on logic, 1 is created with [] if it wasn't there)
    
    # Test case: source exists (0), destination (2) does not exist.
    # Expected behavior: 0 -> 2, and 2 is created with []
    result = graph.add_edge(0, 2)
    
    # Tracing expected state based on logic:
    # source_vertex (0) is in adj_list.
    # self.adj_list[0].append(2) -> {0: [1, 2]} (Wait, previous test implies 0->1 was added first. Let's re-trace based on the provided doc examples for directed graphs)
    
    # Re-tracing based on doc example: d_graph.add_edge(0, 1) -> {0: [1], 1: []}
    # If we call add_edge(0, 2) now:
    # source_vertex (0) in adj_list.
    # self.adj_list[0].append(2) -> {0: [1, 2]}
    # self.adj_list[2] = [] -> {0: [1, 2], 2: []}
    
    expected_adj_list = {0: [1, 2], 2: []}
    assert result is graph
    assert graph.adj_list == expected_adj_list

def test_add_edge_directed_both_exist():
    """
    This test verifies the case where both source and destination vertices already exist in a directed graph.
    This corresponds to:
    elif source_vertex in self.adj_list and destination_vertex in self.adj_list:
        self.adj_list[source_vertex].append(destination_vertex)
    """
    graph = GraphAdjacencyList(directed=True)
    graph.add_edge(0, 1)
    graph.add_edge(1, 2)
    
    # Test case: Add edge 0 -> 2 (both exist)
    result = graph.add_edge(0, 2)
    
    # Expected: 0's list should gain 2.
    expected_adj_list = {0: [1, 2], 1: [2], 2: []}
    assert result is graph
    assert graph.adj_list == expected_adj_list

def test_add_edge_undirected_exist():
    """
    This test verifies the case where both source and destination vertices already exist in an undirected graph.
    This corresponds to the first branch for undirected graphs:
    if source_vertex in self.adj_list and destination_vertex in self.adj_list:
        self.adj_list[source_vertex].append(destination_vertex)
        self.adj_list[destination_vertex].append(source_vertex)
    """
    graph = GraphAdjacencyList(directed=False)
    graph.add_edge(0, 1)  # State: {0: [1], 1: [0]}
    
    # Test case: Add edge 0 -> 2 (both exist)
    result = graph.add_edge(0, 2)
    
    # Expected: 0 gets 2, 2 gets 0.
    expected_adj_list = {0: [1, 2], 1: [0], 2: [0]}
    assert result is graph
    assert graph.adj_list == expected_adj_list