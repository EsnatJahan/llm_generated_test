import pytest
from source_module import dfs_transposed, dfs, add_edge, scc, build_graph, solve_sat

def test_add_edge_basic():
    """Test adding a simple directed edge to the graph."""
    graph = {}
    add_edge(graph, 'A', 'B')
    assert graph == {'A': ['B']}

def test_add_edge_to_new_vertex():
    """Test adding an edge where the source vertex does not exist yet."""
    graph = {}
    add_edge(graph, 'X', 'Y')
    assert graph == {'X': ['Y']}

def test_build_graph_simple_formula():
    """Test building the implication graph for a simple formula."""
    # Formula: (x OR y) AND (~y OR z)
    # Clause 1: (x, False), (y, False) -> Edges: (x -> y), (y -> x)
    # Clause 2: (y, True), (z, False) -> Edges: (y -> z), (~z -> y)
    formula = [
        (('x', False), ('y', False)),
        (('y', True), ('z', False))
    ]
    graph = build_graph(formula)

    # Expected edges based on build_graph logic:
    # 1. (x, F) -> (y, F) => Edge (x, F) -> (y, T)
    # 2. (y, T) -> (z, F) => Edge (y, T) -> (z, T)
    # 3. (y, T) -> (x, T) => Edge (y, T) -> (x, F)
    # 4. (z, F) -> (y, F) => Edge (z, F) -> (y, T)

    # Note: The implementation of build_graph seems to create nodes based on literals (var, neg)
    # and then adds edges based on implications.
    
    # Let's trace based on the provided implementation:
    # Formula: [ (L1a, N1a), (L1b, N1b), (L2a, N2a), (L2b, N2b), ... ]
    # Edge 1: (L1a) -> (~L1b)
    # Edge 2: (L1b) -> (~L1a)

    # Clause 1: (('x', False), ('y', False))
    # Edge 1: ('x', False) -> ('y', True)
    # Edge 2: ('y', False) -> ('x', True)

    # Clause 2: (('y', True), ('z', False))
    # Edge 3: ('y', True) -> ('z', True)
    # Edge 4: ('z', False) -> ('y', False)

    expected_graph = {
        ('x', False): [('y', True)],
        ('y', False): [('x', True)],
        ('y', True): [('z', True)],
        ('z', False): [('y', False)]
    }
    
    assert graph == expected_graph

def test_scc_simple_graph():
    """Test SCC computation on a simple graph structure."""
    # Graph: A -> B, B -> A (SCC {A, B})
    graph = {
        'A': ['B'],
        'B': ['A']
    }
    vertex_scc = scc(graph)
    
    # Since DFS order depends on iteration, we check if A and B are in the same component
    assert vertex_scc['A'] == vertex_scc['B']
    assert len(set(vertex_scc.values())) == 1

def test_scc_linear_graph():
    """Test SCC computation on a linear graph (A -> B -> C)."""
    # Graph: A -> B -> C
    graph = {
        'A': ['B'],
        'B': ['C'],
        'C': []
    }
    vertex_scc = scc(graph)
    
    # In a DAG, each node is its own SCC if we consider the condensation graph, 
    # but scc returns components based on reachability in the transposed graph.
    # For a DAG, each node should typically end up in its own component if the traversal logic is correct.
    assert vertex_scc['A'] != vertex