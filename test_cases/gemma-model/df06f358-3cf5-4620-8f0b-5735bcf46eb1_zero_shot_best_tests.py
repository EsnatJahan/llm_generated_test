from unittest.mock import call
import pytest
from algorithms.graph.graph import DirectedGraph
from source_module import Tarjan

# Helper function to create a simple graph structure for testing
def create_test_graph(edges):
    """Creates a DirectedGraph from a list of edges (u, v)."""
    graph_dict = {}
    nodes = set()
    for u, v in edges:
        nodes.add(u)
        nodes.add(v)
        if u not in graph_dict:
            graph_dict[u] = []
        graph_dict[u].append(v)
    
    # Ensure all nodes are keys, even if they have no outgoing edges
    for node in nodes:
        if node not in graph_dict:
            graph_dict[node] = []
            
    return DirectedGraph(graph_dict)

def test_tarjan_initialization_and_structure():
    """Tests if Tarjan initializes correctly and sets up nodes."""
    # Test case 1: Empty graph
    empty_graph = DirectedGraph({})
    tarjan_empty = Tarjan(empty_graph)
    assert tarjan_empty.graph.nodes == set()
    assert len(tarjan_empty.sccs) == 0

    # Test case 2: Simple graph structure
    edges = [(1, 2), (2, 3)]
    graph = create_test_graph(edges)
    tarjan = Tarjan(graph)
    
    assert tarjan.graph.nodes == {1, 2, 3}
    assert len(tarjan.sccs) == 0 # SCCs are calculated in __init__

    # Check initial state of nodes (index should be None)
    for node in graph.nodes:
        assert node.index is None
        assert hasattr(node, 'lowlink') # lowlink should be initialized or handled by strongconnect

def test_strongconnect_simple_path():
    """Tests strongconnect on a simple linear path (1 -> 2 -> 3)."""
    # Graph: 1 -> 2 -> 3
    edges = [(1, 2), (2, 3)]
    graph = create_test_graph(edges)
    tarjan = Tarjan(graph)

    # Manually trigger strongconnect for node 1 (since __init__ calls it for all unvisited nodes)
    # We need to inspect the internal state or call the method directly if possible, 
    # but since __init__ calls it for all nodes, we rely on the setup.
    
    # Since __init__ iterates over nodes and calls strongconnect if index is None, 
    # we check the final result after initialization.
    
    # Expected SCCs for a DAG: each node is its own SCC if no back edges exist.
    # In 1->2->3, SCCs should be [[3], [2], [1]] (order depends on traversal)
    
    # We rely on the fact that strongconnect is called for all nodes.
    # The order of SCCs depends on the iteration order of graph.nodes.
    
    # Since the implementation relies on DFS order, we check the final set of SCCs.
    assert len(tarjan.sccs) == 3
    
    # Check if all nodes are accounted for in SCCs
    all_nodes_in_sccs = set()
    for scc in tarjan.sccs:
        all_nodes_in_sccs.update(scc)
    assert all_nodes_in_sccs == {1, 2, 3}


def test_strongconnect_simple_cycle():
    """Tests strongconnect on a simple cycle (1 -> 2 -> 1)."""
    # Graph: 1 -> 2, 2 -> 1
    edges = [(1, 2), (2, 1)]
    graph = create_test_graph(edges)
    tarjan = Tarjan(graph)

    # In a cycle, all nodes should belong to one SCC.
    assert len(tarjan.sccs) == 1
    scc = tarjan.sccs[0]
    assert len(scc) == 2
    assert set(scc) == {1, 2}

def test_strongconnect_cycle_with_tail():
    """Tests strongconnect on a graph with a cycle and a tail (1 -> 2 -> 3 -> 2)."""
    # Graph: 1 -> 2, 2 -> 3, 3