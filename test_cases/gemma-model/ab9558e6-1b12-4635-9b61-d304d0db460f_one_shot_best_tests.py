import pytest
from source_module import check_cycle, depth_first_search

def test_check_cycle_no_cycle_dag():
    """Test check_cycle on a Directed Acyclic Graph (DAG) structure."""
    graph = {0:[], 1:[0, 3], 2:[0, 4], 3:[5], 4:[5], 5:[]}
    expected_result = False
    assert check_cycle(graph) == expected_result

def test_check_cycle_with_cycle():
    """Test check_cycle on a graph containing a cycle."""
    # Graph with a cycle: 0 -> 1 -> 2 -> 0
    graph_cyclic = {0:[1], 1:[2], 2:[0]}
    expected_result = True
    assert check_cycle(graph_cyclic) == expected_result

def test_check_cycle_simple_cycle():
    """Test check_cycle on a simple two-node cycle."""
    graph_simple_cycle = {1: [2], 2: [1]}
    expected_result = True
    assert check_cycle(graph_simple_cycle) == expected_result

def test_check_cycle_self_loop_cycle():
    """Test check_cycle when a node has a self-loop (which is a cycle)."""
    graph_self_loop = {0: [0]}
    expected_result = True
    assert check_cycle(graph_self_loop) == expected_result

def test_check_cycle_no_edges():
    """Test check_cycle on a graph with nodes but no edges."""
    graph_no_edges = {0: [], 1: [], 2: []}
    expected_result = False
    assert check_cycle(graph_no_edges) == expected_result

def test_check_cycle_disconnected_dag():
    """Test check_cycle on a graph consisting of disconnected components, none of which have cycles."""
    graph_disconnected = {0: [1], 1: [0], 2: [3], 3: [2]} # Two separate cycles, testing if the initial check handles it correctly (it should find one)
    # Wait, the implementation checks 'any(node not in visited and depth_first_search(...)) for node in graph'.
    # If it starts at 0, it finds the cycle 0-1-0.
    expected_result = True
    assert check_cycle(graph_disconnected) == expected_result

def test_depth_first_search_no_cycle_example():
    """Test depth_first_search on the example graph known to be acyclic."""
    graph = {0:[], 1:[0, 3], 2:[0, 4], 3:[5], 4:[5], 5:[]}
    vertex = 0
    visited = set()
    rec_stk = set()
    expected_result = False
    assert depth_first_search(graph, vertex, visited, rec_stk) == expected_result

def test_depth_first_search_cycle_detection():
    """Test depth_first_search when a back edge is found, indicating a cycle."""
    # Graph with a cycle: 0 -> 1 -> 2 -> 0
    graph_cyclic = {0:[1], 1:[2], 2:[0]}
    vertex = 0
    visited = set()
    rec_stk = set()
    # Since the DFS starts at 0, it should detect the cycle 0->1->2->0
    expected_result = True
    assert depth_first_search(graph_cyclic, vertex, visited, rec_stk) == expected_result

def test_depth_first_search_cycle_detection_direct_back_edge():
    """Test depth_first_search when an edge points back to a node in the recursion stack."""
    # Graph: 0 -> 1, 1 -> 0 (Cycle)
    graph_back_edge = {0:[1], 1:[0]}
    vertex = 0
    visited = set()
    rec_stk = set()
    # DFS(0): visited={0}, rec_stk={0}. Visit neighbor 1.
    #   DFS(1): visited={0, 1}, rec_stk={0, 1}. Visit neighbor 0.
    #     0 is in rec_stk. Returns True.
    expected_result = True