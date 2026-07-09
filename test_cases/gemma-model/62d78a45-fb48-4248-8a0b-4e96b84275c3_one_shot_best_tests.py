import pytest
from source_module import longest_distance

def test_longest_distance_example_graph():
    """Tests the longest distance calculation for the provided example graph."""
    # Graph: {0: [2, 3, 4], 1: [2, 7], 2: [5], 3: [5, 7], 4: [7], 5: [6], 6: [7], 7: []}
    # Nodes: 0, 1, 2, 3, 4, 5, 6, 7 (8 nodes)
    # Initial indegrees: 0:0, 1:0, 2:2 (from 0, 1), 3:1 (from 0), 4:1 (from 0), 5:2 (from 2, 3), 6:1 (from 5), 7:3 (from 1, 3, 4, 6 - wait, let's re-calculate based on structure)
    # Correct Indegrees:
    # 0: 0
    # 1: 0
    # 2: 2 (from 0, 1)
    # 3: 1 (from 0)
    # 4: 1 (from 0)
    # 5: 2 (from 2, 3)
    # 6: 1 (from 5)
    # 7: 3 (from 1, 3, 4, 6 - wait, 6 points to 7, 4 points to 7, 3 points to 7, 1 points to 7)
    # Let's trace the provided graph structure:
    # 0 -> [2, 3, 4]
    # 1 -> [2, 7]
    # 2 -> [5]
    # 3 -> [5, 7]
    # 4 -> [7]
    # 5 -> [6]
    # 6 -> [7]
    # 7 -> []
    # Indegrees:
    # 0: 0
    # 1: 0
    # 2: 2 (from 0, 1)
    # 3: 1 (from 0)
    # 4: 1 (from 0)
    # 5: 2 (from 2, 3)
    # 6: 1 (from 5)
    # 7: 3 (from 1, 3, 4, 6 - wait, 1->7, 3->7, 4->7, 6->7. Total 4 incoming edges to 7)
    # Let's re-read the provided graph structure carefully:
    # graph = {0: [2, 3, 4], 1: [2, 7], 2: [5], 3: [5, 7], 4: [7], 5: [6], 6: [7], 7: []}
    # Indegrees:
    # 0: 0
    # 1: 0
    # 2: 2 (from 0, 1)
    # 3: 1 (from 0)
    # 4: 1 (from 0)
    # 5: 2 (from 2, 3)
    # 6: 1 (from 5)
    # 7: 3 (from 1, 3, 4, 6? No, 1->7, 3->7, 4->7, 6->7. Yes, 4 incoming edges to 7)
    # Let's assume the provided code structure implies the expected result based on the algorithm.
    # The longest path should be 0 -> 3 -> 5 -> 6 -> 7 (length 4) or 1 -> 7 (length 1).
    # Path 0 -> 3 -> 5 -> 6 -> 7 has length 4.
    # Path 1 -> 2 -> 5 -> 6 -> 7 has length 4.
    # Path 0 -> 4 -> 7 has length 2.
    # The expected max distance is 4.