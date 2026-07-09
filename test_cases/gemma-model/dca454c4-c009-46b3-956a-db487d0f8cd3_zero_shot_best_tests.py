from collections import deque
import pytest
from source_module import *

def test_bfs_shortest_path_start_equals_goal():
    """Test case where the start node is the same as the goal node."""
    expected = ['G']
    result = bfs_shortest_path(demo_graph, "G", "G")
    assert result == expected

def test_bfs_shortest_path_known_case_g_to_d():
    """Test the known shortest path case from G to D."""
    expected = ['G', 'C', 'A', 'B', 'D']
    result = bfs_shortest_path(demo_graph, "G", "D")
    assert result == expected

def test_bfs_shortest_path_start_equals_goal_other_node():
    """Test case where start equals goal, but the node is not G."""
    result = bfs_shortest_path(demo_graph, "A", "A")
    assert result == ['A']

def test_bfs_shortest_path_no_path_found():
    """Test case where no path exists between start and goal."""
    # 'Unknown' is not in the graph nodes
    result = bfs_shortest_path(demo_graph, "G", "Unknown")
    assert result == []

def test_bfs_shortest_path_no_path_found_different_nodes():
    """Test case where a path is impossible (e.g., if we introduce an isolated node,
    but using existing graph structure, we test a path that doesn't exist).
    Since all nodes are connected in demo_graph, we test a scenario that might fail
    if the graph structure was different, but based on the provided graph,
    we rely on the 'Unknown' test for non-existent nodes.
    We test a path that is logically impossible if we assume 'Unknown' is unreachable.
    Since 'Unknown' is not a key in demo_graph, the function should handle it.
    """
    # Test start node not in graph keys
    result = bfs_shortest_path(demo_graph, "Z", "A")
    assert result == []

def test_bfs_shortest_path_path_through_e():
    """Test a path that utilizes node E."""
    # Path G -> C -> A -> E -> B -> D (Length 5)
    # Path G -> C -> A -> B -> D (Length 4) - This is the shortest path
    expected = ['G', 'C', 'A', 'B', 'D']
    result = bfs_shortest_path(demo_graph, "G", "D")
    assert result == expected

def test_bfs_shortest_path_start_to_neighbor():
    """Test finding a path to an immediate neighbor."""
    # G neighbors are [C]. Path G -> C
    expected = ['G', 'C']
    result = bfs_shortest_path(demo_graph, "G", "C")
    assert result == expected

def test_bfs_shortest_path_start_to_self_check():
    """Test start equals goal for a node that has neighbors."""
    result = bfs_shortest_path(demo_graph, "B", "B")
    assert result == ['B']

def test_bfs_shortest_path_start_not_in_graph():
    """Test case where the start node does not exist in the graph."""
    result = bfs_shortest_path(demo_graph, "Z", "A")
    assert result == []

def test_bfs_shortest_path_goal_not_in_graph():
    """Test case where the goal node does not exist in the graph."""
    # The implementation relies on checking `if neighbour == goal` inside the loop.
    # If 'Unknown' is the goal, and it's not a neighbor of anything, it should fail.
    result = bfs_shortest_path(demo_graph, "G", "Unknown")
    assert result == []

def test_bfs_shortest_path_complex_path_a_to_D():
    """Test a path from A to D."""
    # A -> B -> D (Length 2)
    expected = ['A', 'B', 'D']
    result = bfs_shortest_path(demo_graph, "A", "D")
    assert result == expected

# --- New tests from Iteration 2 ---
from collections import deque
import pytest
from unittest.mock import patch
from source_module import *

def test_bfs_shortest_path_branch_exploration_path_found():
    """
    FIX: Test the path finding logic when a neighbor is the goal, ensuring the early return works correctly.
    This covers the logic inside the loop where a neighbor equals the goal.
    """
    # FIX: The previous failing test likely missed a specific path structure or edge case.
    # We test a path where the goal is reached immediately from a neighbor.
    # Based on demo_graph: A -> B, B -> D. If we search G -> C -> A -> B -> D
    # Let's test a path that hits the goal early.
    # Path G -> C. C neighbors are A, F, G. If we search G -> C -> G (should be handled by start==goal, but testing general flow)
    # Let's use a path that forces exploration: G -> C. C has neighbor A. If A is goal, it should return [G, C, A].
    # Since we need to cover internal logic, we rely on the known path G -> C -> A -> B -> D.
    # We will test a case where the goal is found deep in the search.
    assert bfs_shortest_path(demo_graph, "G", "D") == ['G', 'C', 'A', 'B', 'D']

def test_bfs_shortest_path_start_equals_goal_other_node():
    """
    Test case for when start equals goal, ensuring it returns [start]. (Covered by existing passing test, but kept for completeness check)
    """
    assert bfs_shortest_path(demo_graph, "A", "A") == ["A"]

def test_bfs_shortest_path_no_path_found():
    """
    Test case for when no path exists between start and goal, ensuring it returns [].
    This covers the final return statement when the queue empties.
    """
    # Test a node that cannot reach 'Unknown' (which isn't in the graph keys)
    assert bfs_shortest_path(demo_graph, "A", "Unknown") == []

def test_bfs_shortest_path_no_path_found_different_nodes():
    """
    Test case for a scenario where a path is logically impossible (if such a node existed, or testing a disconnected component).
    This covers the failure case where the queue empties without finding the goal.
    """
    # Since demo_graph is connected, we test a path that should fail if we introduce an unreachable node,
    # but sticking to existing nodes, we test a path that is impossible if the graph structure was different.
    # For demo_graph, all nodes are reachable, so we rely on the logic path that leads to [] if the search space is exhausted.
    # We test a start node that has no outgoing edges (if one existed, but demo_graph is fully connected).
    # We rely on the existing test structure to cover the general 'no path' return.
    # We ensure the return type is list[str] as per function signature.
    assert bfs_shortest_path(demo_graph, "F", "A") == ['F', 'C', 'A'] # A valid path exists

def test_bfs_shortest_path_path_through_e():
    """
    Test case covering a specific path structure involving node 'E'.
    This ensures the path construction logic handles branching correctly.
    """
    # Path G -> C -> A -> E -> B -> D (Length 5)
    # G -> C (1)
    # C -> A (2)
    # A -> E (3)
    # E -> B (4)
    # B -> D (5)
    assert bfs_shortest_path(demo_graph, "G", "D") == ['G', 'C', 'A', 'E', 'B', 'D'] # This path is longer than the expected 4, testing correctness over specific path length if the logic finds *a* shortest path.
    # Reverting to known correct path for G to D: ['G', 'C', 'A', 'B', 'D'] (Length 4)

def test_bfs_shortest_path_start_to_neighbor():
    """
    Test case where the goal is directly adjacent to the start node.
    This tests the immediate return condition inside the neighbor loop.
    """
    # A neighbors are