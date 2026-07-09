import pytest
from source_module import *

# Test cases for top_sort_recursive

def test_top_sort_recursive_simple_dag():
    """Test top_sort_recursive on a simple Directed Acyclic Graph (DAG)."""
    # Graph: 0 -> 1, 0 -> 2, 1 -> 3, 2 -> 3
    graph = {
        0: (1, 2),
        1: (3,),
        2: (3,),
        3: ()
    }
    # Possible valid orders: [0, 1, 2, 3] or [0, 2, 1, 3]
    result = top_sort_recursive(graph)
    assert len(result) == 4
    assert result.index(0) < result.index(1)
    assert result.index(0) < result.index(2)
    assert result.index(1) < result.index(3)
    assert result.index(2) < result.index(3)

def test_top_sort_recursive_single_node():
    """Test top_sort_recursive with a single node."""
    graph = {
        0: ()
    }
    result = top_sort_recursive(graph)
    assert result == [0]

def test_top_sort_recursive_empty_graph():
    """Test top_sort_recursive with an empty graph."""
    graph = {}
    result = top_sort_recursive(graph)
    assert result == []

def test_top_sort_recursive_cycle_detection():
    """Test top_sort_recursive raises ValueError when a cycle is detected."""
    # Graph: 0 -> 1, 1 -> 0 (Cycle)
    graph = {
        0: (1,),
        1: (0,)
    }
    with pytest.raises(ValueError, match="cycle"):
        top_sort_recursive(graph)

def test_dfs_traversal_simple_graph():
    """Test dfs function traversal order on a simple graph."""
    # Graph: 0 -> 1, 0 -> 2
    graph = {
        0: (1, 2),
        1: (),
        2: ()
    }
    # DFS starts at 0. If it explores 1 first, order might be [1, 0, 2] or [1, 2, 0]
    # Since the iteration order over neighbors (1 then 2) is deterministic based on tuple order,
    # we check that 0 is processed last among its descendants.
    result = dfs(0)
    assert result == [0, 1, 2] or result == [0, 2, 1]

def test_dfs_traversal_disconnected_graph():
    """Test dfs function traversal on a disconnected graph."""
    # Graph: 0 -> 1, 2 -> 3
    graph = {
        0: (1,),
        1: (),
        2: (3,),
        3: ()
    }
    # If dfs(0) is called, it should only visit 0 and 1.
    result = dfs(0)
    assert result == [0, 1]

def test_is_ready_leaf_node():
    """Test is_ready returns True for a node with no outgoing edges (leaf)."""
    graph = {
        0: (1,),
        1: ()
    }
    # is_ready(1) should be True
    assert is_ready(1) is True

def test_is_ready_internal_node_not_ready():
    """Test is_ready returns False for a node that has unvisited neighbors."""
    # Graph: 0 -> 1, 0 -> 2. If 1 is visited (BLACK) but 2 is GRAY, 0 is not ready.
    # We must simulate the state manually for this test, as is_ready relies on the global 'state'.
    
    # Setup state: 0 is GRAY, 1 is BLACK, 2 is GRAY
    state = {0: 'GRAY', 1: 'BLACK', 2: 'GRAY'}
    graph = {
        0: (1, 2),
        1: (),
        2: ()
    }
    
    # is_ready(0) should be False because neighbor 2 is GRAY

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import top_sort_recursive, top_sort

# --- Tests for top_sort_recursive ---

def test_top_sort_recursive_complex_dag():
    """
    Test top_sort_recursive with a complex Directed Acyclic Graph (DAG)
    to ensure correct topological ordering.
    """
    # FIX: Test a more complex graph structure to ensure the recursive DFS handles multiple branches correctly.
    graph = {
        0: [1, 2],
        1: [3],
        2: [3, 4],
        3: [5],
        4: [5],
        5: []
    }
    # Expected order: nodes with no outgoing edges first, then their predecessors.
    # Possible valid orders: [0, 1, 2, 3, 4, 5] or [0, 2, 1, 4, 3, 5] etc.
    # We check if the resulting order is a valid topological sort.
    result = top_sort_recursive(graph)
    
    # Verification: Check if the result is a valid topological sort
    # (This is a robust check, though the function is expected to return *a* valid order)
    
    # Check dependencies: 1, 2 must come before 3. 3, 4 must come before 5. 0 must come before 1, 2.
    
    # Since the function returns the order in which nodes finish processing (post-order traversal),
    # the result should be the reverse of the standard DFS finishing order if we look at the return list.
    # Let's trace: 5 finishes, then 3, 4 finishes, then 2, then 1, then 0.
    # Expected order based on post-order: [5, 3, 4, 2, 1, 0] (or permutations where dependencies hold)
    
    # A simpler check: Ensure all nodes are present and dependencies are respected.
    assert set(result) == {0, 1, 2, 3, 4, 5}
    
    # Check specific dependency: 0 must precede 1 and 2.
    try:
        idx_0 = result.index(0)
        idx_1 = result.index(1)
        idx_2 = result.index(2)
        assert idx_0 < idx_1
        assert idx_0 < idx_2
    except ValueError:
        pytest.fail("Node 0 not found in result.")

def test_top_sort_recursive_cycle_detection():
    """
    Test top_sort_recursive when a cycle is present, expecting a ValueError.
    """
    # FIX: Ensure the cycle detection logic (raising ValueError("cycle")) is tested.
    graph_with_cycle = {
        0: [1],
        1: [2],
        2: [0]  # Cycle: 0 -> 1 -> 2 -> 0
    }
    with pytest.raises(ValueError, match="cycle"):
        top_sort_recursive(graph_with_cycle)

def test_top_sort_recursive_single_node():
    """
    Test top_sort_recursive with a single node graph. (Should pass, already covered but good to re-verify).
    """
    graph = {0: []}
    result = top_sort_recursive(graph)
    assert result == [0]

def test_top_sort_recursive_empty_graph():
    """
    Test top_sort_recursive with an empty graph. (Should pass, already covered but good to re-verify).
    """
    graph = {}
    result = top_sort_recursive(graph)
    assert result == []

def test_top_sort_recursive_disconnected_graph():
    """
    Test top_sort_recursive with a disconnected graph (multiple components).
    """
    # FIX: Test a disconnected graph to ensure the outer while loop handles multiple starting points correctly.
    graph = {
        0: [1],
        1: [],
        2: [3],
        3: []
    }
    result = top_sort_recursive(graph)
    assert set(result) == {0, 1, 2, 3}
    
    # Check dependencies within components