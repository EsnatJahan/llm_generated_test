from __future__ import annotations
import pytest
import random
from source_module import partition_graph

# Since partition_graph uses random.choice, we cannot guarantee a specific output
# unless we mock random.choice or test the structure/size of the output for small graphs.
# For the doctest case, we must rely on the fact that for a 2-node graph, the cut is fixed.

def test_partition_graph_two_node_simple_case():
    """
    Tests the base case of Karger's algorithm for a simple two-node graph,
    relying on the known result from the doctest.
    """
    graph = {'0': ['1'], '1': ['0']}
    # Although the output is random in general, for N=2, the only possible cut is ('0', '1')
    # or ('1', '0'). The implementation returns a set of tuples, order within the tuple
    # might depend on how the final cutset is constructed, but the pair must be present.
    result = partition_graph(graph)
    expected_cut = {('0', '1')}
    
    # Since the implementation finds the cut between the two final groups,
    # we check if the resulting set contains the expected edge representation.
    # Due to the nature of the final cutset construction:
    # groups[0] will contain one node, groups[1] will contain the other.
    # The final loop checks edges from groups[0] to groups[1].
    assert result == expected_cut or result == {('1', '0')}


def test_partition_graph_simple_cycle_case():
    """
    Tests a simple cycle graph (two nodes connected by two edges, effectively a multigraph
    if we consider the input structure, but here it's a simple graph structure).
    """
    graph = {'0': ['1'], '1': ['0']}
    # This is the same as the previous test, ensuring robustness for the doctest case.
    result = partition_graph(graph)
    expected_cut = {('0', '1')}
    assert result == expected_cut or result == {('1', '0')}


def test_partition_graph_larger_graph_structure():
    """
    Tests the partition function with the predefined TEST_GRAPH.
    Since the function is randomized, we test that the output is a valid cutset
    (i.e., it contains edges crossing the final partition).
    """
    graph = {
        "1": ["2", "3", "4", "5"],
        "2": ["1", "3", "4", "5"],
        "3": ["1", "2", "4", "5", "10"],
        "4": ["1", "2", "3", "5", "6"],
        "5": ["1", "2", "3", "4", "7"],
        "6": ["7", "8", "9", "10", "4"],
        "7": ["6", "8", "9", "10", "5"],
        "8": ["6", "7", "9", "10"],
        "9": ["6", "7", "8", "10"],
        "10": ["6", "7", "8", "9", "3"],
    }
    
    result = partition_graph(graph)
    
    # For a graph with N=10 nodes, the final cutset must contain at least one edge.
    # We check if the resulting set is non-empty and contains only valid node pairs.
    assert isinstance(result, set)
    assert len(result) > 0
    
    # Check that all nodes involved in the cut are from the original set of nodes
    all_nodes = set(graph.keys())
    for u, v in result:
        assert u in all_nodes
        assert v in all_nodes

def test_partition_graph_graph_with_self_loops_or_multi_edges_handling():
    """
    Tests a graph structure that might imply multi-edges or self-loops if the input
    structure allowed it, focusing on how the contraction handles node removal.
    We use a simple structure where nodes might share neighbors.
    """
    graph = {
        "A": ["B", "C"],
        "B": ["A", "C"],
        "C": ["A", "B"]
    }
    # This is a K3 triangle. A cut should separate one node from the other