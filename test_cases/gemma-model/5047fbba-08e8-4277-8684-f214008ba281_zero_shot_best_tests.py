import pytest
from source_module import Dijkstra

def test_dijkstra_initialization():
    """Test that the Dijkstra object initializes correctly with the given vertex count."""
    vertex_count = 5
    d = Dijkstra(vertex_count)
    assert d.vertex_count == vertex_count
    # Check if the graph is initialized as a square matrix of zeros
    assert len(d.graph) == vertex_count
    assert all(len(row) == vertex_count for row in d.graph)
    assert all(cell == 0 for row in d.graph for cell in row)

def test_min_distance_finds_closest_unvisited():
    """Test min_distance finds the unvisited vertex with the minimum distance."""
    d = Dijkstra(3)
    # dist: distances from source (or current state)
    dist = [10, 5, 20]
    # min_dist_set: tracks visited nodes
    min_dist_set = [False, True, False]  # Node 1 is visited

    # Expected: Node 0 (dist 10) vs Node 2 (dist 20). Node 0 is smaller.
    result = d.min_distance(dist, min_dist_set)
    assert result == 0

    # Test case where the minimum is the last unvisited node
    dist_2 = [10, 20, 5]
    min_dist_set_2 = [True, False, True]  # Node 1 and 2 are visited

    # Expected: Node 0 (dist 10) is the only unvisited node.
    result_2 = d.min_distance(dist_2, min_dist_set_2)
    assert result_2 == 0

    # Test case where all are visited (should behave based on initialization, though logic implies it finds *something*)
    dist_3 = [1, 2, 3]
    min_dist_set_3 = [True, True, True]
    # Since min_dist starts at inf and no target satisfies min_dist_set[target] == False,
    # the loop finishes, and min_index is never assigned if the initial state is all True.
    # However, the implementation relies on finding a minimum. If all are True, it returns the last index checked that satisfied the condition, or the initial value if none did.
    # Let's trace: min_dist = inf. Loop runs. If min_dist_set[target] is True, continue. If dist[target] < min_dist, update.
    # If all are True, min_dist remains inf, min_index is never set. This suggests an issue if all are visited.
    # Based on the code: if all are True, min_index is never assigned, which will cause an UnboundLocalError if not handled.
    # Re-reading: min_index is only assigned inside the loop if dist[target] < min_dist. If all are True, min_dist remains inf, and min_index is undefined.
    # Assuming the context of Dijkstra ensures this is only called when there is an unvisited node, we test the case where one is unvisited.
    
    # Test case where the minimum is the first unvisited node
    dist_4 = [100, 1, 200]
    min_dist_set_4 = [False, True, True]
    result_4 = d.min_distance(dist_4, min_dist_set_4)
    assert result_4 == 0

def test_dijkstra_simple_path():
    """Test Dijkstra's algorithm on a simple graph to check distance calculation."""
    # Graph setup: 3 vertices (0, 1, 2)
    # Edges: 0->1 (weight 10), 0->2 (weight 5), 1->2 (weight 2)
    vertex_count = 3
    d = Dijkstra(vertex_count)
    
    # Set graph weights (assuming graph[i][j] is the weight from i to j)
    d.graph[0][1] = 10
    d.graph[0][2] = 5
    d.graph[1][2] = 2
    # All other edges are 0 (or effectively infinity if we consider 0 as no edge, but the code checks <= 0)

    src = 0
    # Expected distances:
    # dist[0]

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import Dijkstra

def test_min_distance_finds_closest_unvisited():
    """
    Test min_distance when some nodes are visited and others are not,
    ensuring it correctly finds the unvisited node with the minimum distance.
    This targets the logic in min_distance.
    """
    # Setup: vertex_count = 4
    dijkstra = Dijkstra(4)
    
    # dist: distances from source. We set some to infinity (unvisited/unreachable)
    # Node 0: 10 (visited)
    # Node 1: 5 (unvisited, should be chosen)
    # Node 2: 20 (unvisited)
    # Node 3: 1 (unvisited, should be chosen)
    dist = [10, 5, 20, 1]
    
    # min_dist_set: True means visited
    # Node 0: True (visited)
    # Node 1: False (unvisited)
    # Node 2: False (unvisited)
    # Node 3: False (unvisited)
    min_dist_set = [True, False, False, False]
    
    # Expected: Node 3 has the minimum distance (1) among unvisited nodes.
    expected_index = 3
    assert dijkstra.min_distance(dist, min_dist_set) == expected_index

def test_dijkstra_simple_path():
    """
    Test the dijkstra algorithm with a simple graph structure where paths are clear.
    This is a passing test, but we keep it for completeness as per instructions,
    though the focus is on uncovered branches.
    """
    # Setup: 3 nodes (0, 1, 2)
    dijkstra = Dijkstra(3)
    # Graph: 0 -> 1 (weight 1), 0 -> 2 (weight 4), 1 -> 2 (weight 2)
    dijkstra.graph = [
        [0, 1, 4],  # From 0
        [0, 0, 2],  # From 1
        [0, 0, 0]   # From 2
    ]
    src = 0
    
    # Expected result: dist[0]=0, dist[1]=1, dist[2]=3 (via 0->1->2, cost 1+2=3)
    expected_dist = [0, 1, 3]
    result = dijkstra.dijkstra(src)
    assert result == expected_dist

def test_dijkstra_uncovered_branch_1_initial_selection():
    """
    FIX: This test targets the first iteration of the main loop in dijkstra,
    specifically testing the selection of the initial source node when all distances
    are infinity except for the source itself.
    This covers the logic around line 31/32 (finding the first unvisited node).
    """
    # Setup: 3 nodes (0, 1, 2)
    dijkstra = Dijkstra(3)
    # Graph: Fully connected, all weights positive (or zero, handled by condition)
    dijkstra.graph = [
        [0, 1, 5],
        [1, 0, 1],
        [5, 1, 0]
    ]
    src = 0
    
    # Initial state: dist = [0, inf, inf], min_dist_set = [F, F, F]
    # Iteration 1: source should be 0 (dist[0]=0). min_dist_set[0] becomes True.
    # The loop runs vertex_count times (3 times).
    
    # We need to mock min_distance to ensure we test the flow, but since we are
    # testing the internal logic flow, we rely on the actual implementation.
    
    # Expected trace for Iteration 1:
    # min_distance should return 0.
    # min_dist_set[0] becomes True.
    # Updates neighbors of 0:
    # Target 1: dist[1] = min(inf, dist[0] + graph[0][1]) = 0 + 1 = 1
    # Target 2: dist[2] = min(inf, dist[0] + graph[0][2]) = 0 +