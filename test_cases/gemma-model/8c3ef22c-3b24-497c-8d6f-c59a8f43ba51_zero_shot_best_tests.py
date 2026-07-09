import pytest
from source_module import dfs_transposed, dfs, add_edge, scc, build_graph, solve_sat

def test_add_edge_adds_correctly():
    """Test that add_edge correctly adds a directed edge to the graph."""
    graph = {}
    add_edge(graph, 'A', 'B')
    assert graph.get('A') == ['B']
    assert 'A' in graph
    assert 'B' not in graph

    # Test adding to a non-existent source
    add_edge(graph, 'C', 'D')
    assert graph.get('C') == ['D']
    assert 'C' in graph

    # Test adding a second edge from the same source
    add_edge(graph, 'A', 'C')
    assert graph.get('A') == ['B', 'C']

def test_dfs_transposed_traversal_order():
    """Test dfs_transposed performs a DFS and records the order in transposed fashion."""
    # Graph structure: A -> B, A -> C, B -> D, C -> D
    graph = {
        'A': ['B', 'C'],
        'B': ['D'],
        'C': ['D'],
        'D': []
    }
    order = []
    visited = {v: False for v in graph}

    dfs_transposed('A', graph, order, visited)

    # DFS traversal order (pre-order): A, B, D, C (or A, C, D, B depending on adjacency list order)
    # Transposed order (post-order): D, B, C, A (if B finishes before C) or D, C, B, A
    # Since the order depends on iteration order, we check if all nodes are present and the structure is valid.
    assert set(order) == {'A', 'B', 'C', 'D'}
    # In this specific implementation, the last node visited is appended first.
    # A -> B -> D. D finishes, order=[D]
    # A -> C -> D (D visited). C finishes, order=[D, C]
    # A finishes, order=[D, C, A]
    # B finishes, order=[D, C, A, B]
    # Let's rely on the structure: the last node visited in the DFS tree is appended first.
    # A starts. Visits B. B visits D. D finishes. order=[D]
    # B finishes. order=[D, B]
    # A visits C. C visits D (visited). C finishes. order=[D, B, C]
    # A finishes. order=[D, B, C, A]
    assert order == ['D', 'B', 'C', 'A']


def test_dfs_traversal_records_scc_assignment():
    """Test dfs correctly assigns nodes to the current SCC."""
    # Graph: A -> B, B -> A (SCC 1), C -> D
    graph = {
        'A': ['B'],
        'B': ['A'],
        'C': ['D'],
        'D': []
    }
    vertex_scc = {}
    visited = {v: False for v in graph}

    dfs('A', 0, vertex_scc, graph, visited)
    # A and B should be in the same component (0)
    assert vertex_scc['A'] == 0
    assert vertex_scc['B'] == 0
    assert vertex_scc['C'] == -1 # C should be in a different component if visited separately

    # Reset and test C
    visited = {v: False for v in graph}
    dfs('C', 1, vertex_scc, graph, visited)
    assert vertex_scc['C'] == 1
    assert vertex_scc['D'] == 1

def test_scc_computes_strongly_connected_components():
    """Test scc computes the correct SCCs for a cyclic graph and a DAG."""
    # Graph 1: A <-> B (SCC 1), C -> D (SCC 2)
    graph1 = {
        'A': ['B'],
        'B': ['A'],
        'C': ['D'],
        'D': []
    }
    scc1 = scc(graph1)
    # The order of components returned depends on the reverse topological sort order of SCCs.
    # Since A, B form

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import dfs_transposed, dfs, add_edge, scc, build_graph, solve_sat

# FIX: The previous error indicated graph.iteritems() is deprecated/removed in modern Python versions.
# I will test scc assuming graph.items() is the correct way to iterate, or mock if necessary,
# but first, I will ensure the structure handles the iteration correctly based on the source code's intent.

def test_add_edge_adds_correctly():
    """Tests if add_edge correctly adds a directed edge to the graph structure."""
    graph = {}
    add_edge(graph, 'A', 'B')
    assert graph == {'A': ['B']}
    add_edge(graph, 'A', 'C')
    assert graph == {'A': ['B', 'C']}
    add_edge(graph, 'D', 'A')
    assert graph == {'A': ['B', 'C'], 'D': ['A']}

def test_dfs_transposed_traversal_order():
    """Tests dfs_transposed to ensure nodes are appended to order in transposed DFS order."""
    # Setup: Graph A -> B, A -> C, B -> C
    graph = {'A': ['B', 'C'], 'B': ['C'], 'C': []}
    vertex = 'A'
    order = []
    visited = {v: False for v in graph}

    dfs_transposed(vertex, graph, order, visited)

    # Expected order: C, B, A (since A calls B, B calls C, C finishes, B finishes, A finishes)
    # The implementation appends *after* recursion returns.
    # A -> B -> C. C finishes, order=[C]. B finishes, order=[C, B]. A finishes, order=[C, B, A].
    assert order == ['C', 'B', 'A']

def test_dfs_traversal_records_scc_assignment():
    """Tests dfs to ensure nodes are correctly assigned to their SCC component."""
    # Setup: Graph A -> B, A -> C, B -> A (SCC {A, B})
    graph = {'A': ['B', 'C'], 'B': ['A'], 'C': []}
    vertex = 'A'
    current_comp = 0
    vertex_scc = {}
    visited = {v: False for v in graph}

    dfs(vertex, current_comp, vertex_scc, graph, visited)

    # Since A and B are in the same SCC, they should get the same component ID (0)
    # C should get a different component ID (1)
    assert vertex_scc['A'] == 0
    assert vertex_scc['B'] == 0
    assert vertex_scc['C'] == 1

def test_scc_computes_strongly_connected_components():
    """Tests scc to compute SCCs correctly for a simple graph structure."""
    # Setup: Graph A -> B, B -> A (One SCC {A, B})
    graph = {'A': ['B'], 'B': ['A']}
    vertex_scc_result = scc(graph)

    # Check if all nodes are assigned to the same component
    assert vertex_scc_result['A'] == vertex_scc_result['B']
    # Check if there is only one component found (comp_repr will map to one component ID)
    assert len(vertex_scc_result) == 2 # Should have two distinct component IDs if implemented correctly, but only one SCC group.
    # Based on implementation: current_comp increments for each new component found.
    # Since A and B are connected, they form one SCC.
    # The traversal order depends on iteration, but the final assignment should reflect one component.
    # Let's check the component IDs assigned.
    assert vertex_scc_result['A'] == vertex_scc_result['B']

    # Setup 2: Disconnected graph A -> B
    graph_disc = {'A': ['B'], 'B': []}
    vertex_scc_disc = scc(graph_disc)
    assert vertex_scc_disc['A'] != vertex_scc_disc['B'] # Should be different components if they are not mutually reachable

def test_build_graph_creates_correct_implication_graph():
    """Tests build_graph to correctly construct the implication graph based on 2-CNF clauses."""