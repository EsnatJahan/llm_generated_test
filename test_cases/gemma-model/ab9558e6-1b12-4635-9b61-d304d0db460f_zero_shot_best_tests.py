from unittest.mock import call
import pytest
from source_module import check_cycle, depth_first_search

def test_check_cycle_no_cycle_acyclic_dag():
    """
    Tests check_cycle with a Directed Acyclic Graph (DAG) structure where no cycle exists.
    Based on doctest: check_cycle({0:[], 1:[0, 3], 2:[0, 4], 3:[5], 4:[5], 5:[]}) == False
    """
    graph = {0:[], 1:[0, 3], 2:[0, 4], 3:[5], 4:[5], 5:[]}
    assert check_cycle(graph) is False

def test_check_cycle_with_cycle():
    """
    Tests check_cycle with a graph known to contain a cycle.
    Based on doctest: check_cycle({0:[1, 2], 1:[2], 2:[0, 3], 3:[3]}) == True
    """
    graph = {0:[1, 2], 1:[2], 2:[0, 3], 3:[3]}
    assert check_cycle(graph) is True

def test_check_cycle_simple_cycle():
    """
    Tests check_cycle with a simple two-node cycle.
    Graph: 0 -> 1, 1 -> 0
    """
    graph = {0: [1], 1: [0]}
    assert check_cycle(graph) is True

def test_check_cycle_self_loop_cycle():
    """
    Tests check_cycle with a graph containing a self-loop (a cycle).
    Graph: 0 -> 0
    """
    graph = {0: [0]}
    assert check_cycle(graph) is True

def test_check_cycle_empty_graph():
    """
    Tests check_cycle with an empty graph (no nodes).
    """
    graph = {}
    assert check_cycle(graph) is False

def test_check_cycle_single_node_no_edge():
    """
    Tests check_cycle with a single node and no outgoing edges.
    """
    graph = {0: []}
    assert check_cycle(graph) is False

def test_check_cycle_single_node_self_loop():
    """
    Tests check_cycle with a single node and a self-loop (cycle).
    """
    graph = {0: [0]}
    assert check_cycle(graph) is True

def test_check_cycle_disconnected_acyclic():
    """
    Tests check_cycle with a disconnected graph that is acyclic.
    """
    graph = {0: [1], 1: [], 2: [3], 3: []}
    assert check_cycle(graph) is False

def test_check_cycle_disconnected_cyclic():
    """
    Tests check_cycle with a disconnected graph containing a cycle.
    """
    graph = {0: [1], 1: [0], 2: [3], 3: [2]}
    assert check_cycle(graph) is True

def test_depth_first_search_no_cycle_base_case():
    """
    Tests depth_first_search on a simple acyclic path starting from node 0.
    Based on doctest: depth_first_search({0:[], 1:[0, 3], 2:[0, 4], 3:[5], 4:[5], 5:[]}, 0, set(), set()) == False
    """
    graph = {0:[], 1:[0, 3], 2:[0, 4], 3:[5], 4:[5], 5:[]}
    # We only test the specific call mentioned in the doctest
    assert depth_first_search(graph, 0, set(), set()) is False

def test_depth_first_search_cycle_detection():
    """
    Tests depth_first_search when a back edge to a node in the recursion stack is found, indicating a cycle.
    Test case: 0 -> 1 -> 2 -> 0
    """
    graph = {0: [1], 1: [2], 2: [0]}
    # Start DFS from 0
    assert depth_first_search(graph, 0, set(), set()) is True