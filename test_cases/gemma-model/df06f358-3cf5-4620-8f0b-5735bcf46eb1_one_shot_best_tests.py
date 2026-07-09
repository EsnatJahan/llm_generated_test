from unittest.mock import call
import pytest
from algorithms.graph.graph import DirectedGraph
from source_module import Tarjan

# Helper function to create a DirectedGraph from an adjacency list representation
def create_directed_graph(adj_list):
    """Creates a DirectedGraph instance from a dictionary adjacency list."""
    return DirectedGraph(adj_list)

def test_tarjan_initialization_and_structure():
    """Tests if Tarjan initializes correctly, sets up nodes, and runs the main loop."""
    # Graph: 0 -> 1, 1 -> 0 (SCC: {0, 1}), 2 -> 3 (SCC: {2}, {3})
    adj_list = {
        0: [1],
        1: [0],
        2: [3],
        3: []
    }
    graph = create_directed_graph(adj_list)
    tarjan = Tarjan(graph)

    # Check if nodes were indexed (should be 0, 1, 2, 3)
    assert len(graph.nodes) == 4
    for node in graph.nodes:
        assert node.index is not None
        assert hasattr(node, 'lowlink')
        assert node.index is not None

    # Check if SCCs were found (should be 2 SCCs: {0, 1} and {2}, {3} depending on traversal order)
    # Tarjan's order depends on node iteration order, but we expect 3 components if 2->3 is a separate path.
    # For this specific graph, {0, 1} is one SCC, {2} is one, {3} is one.
    assert len(tarjan.sccs) == 3

    # Check the content of SCCs (order within SCCs and order of SCCs might vary)
    scc_sets = set()
    for scc in tarjan.sccs:
        scc_set = set(scc)
        scc_sets.add(frozenset(scc_set))

    # Expected SCCs: {0, 1}, {2}, {3}
    expected_sccs = {frozenset({0, 1}), frozenset({2}), frozenset({3})}
    assert scc_sets == expected_sccs


def test_strongconnect_simple_cycle():
    """Tests strongconnect on a simple cycle (A -> B -> A)."""
    # Graph: 0 -> 1, 1 -> 0
    adj_list = {
        0: [1],
        1: [0]
    }
    graph = create_directed_graph(adj_list)
    tarjan = Tarjan(graph) # Re-initialize to ensure clean state, though strongconnect is called in __init__

    # Manually test strongconnect starting from node 0 (or let __init__ handle it)
    # Since __init__ iterates over nodes, we test the logic flow by focusing on the result after initialization.
    # We rely on __init__ to call strongconnect for all unvisited nodes.

    # Check if SCCs were found (should be 1 SCC: {0, 1})
    assert len(tarjan.sccs) == 1
    scc = tarjan.sccs[0]
    assert len(scc) == 2
    assert set(scc) == {0, 1}


def test_strongconnect_linear_chain():
    """Tests strongconnect on a linear chain (0 -> 1 -> 2)."""
    # Graph: 0 -> 1, 1 -> 2
    adj_list = {
        0: [1],
        1: [2],
        2: []
    }
    graph = create_directed_graph(adj_list)
    tarjan = Tarjan(graph)

    # Expected SCCs: {0}, {1}, {2} (since no back edges)
    assert len(tarjan.sccs) == 3
    scc_sets = {frozenset(scc) for scc in tarjan.sccs}
    expected_sccs = {frozenset({0}), frozenset({1}), frozenset({2})}
    assert scc_sets == expected_sccs


def test_strongconnect_with_cross_edge_and_back_edge():
    """Tests strongconnect involving a back edge and a cross edge."""
    # Graph: 0 -> 1, 1 ->