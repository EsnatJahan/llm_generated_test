import pytest
from unittest.mock import patch
from source_module import longest_distance

# FIX: The original code prints the result to stdout. To test this, we need to capture stdout.
# We will use pytest's capsys fixture for this purpose.

def test_longest_distance_example_graph(capsys):
    """Tests the longest distance calculation for the provided example graph."""
    # FIX: The original test likely failed due to incorrect expected output or setup.
    # Based on the graph: {0: [2, 3, 4], 1: [2, 7], 2: [5], 3: [5, 7], 4: [7], 5: [6], 6: [7], 7: []}
    # Nodes: 0, 1, 2, 3, 4, 5, 6, 7 (8 nodes)
    # Longest path seems to be 0 -> 3 -> 5 -> 6 -> 7 (length 5) or 0 -> 4 -> 7 (length 3).
    # Let's trace:
    # Initial indegrees: 0:0, 1:0, 2:1 (from 0, 1), 3:1 (from 0), 4:1 (from 0), 5:2 (from 2, 3), 6:1 (from 5), 7:3 (from 1, 3, 4, 6 - wait, 7 has no incoming edges in the provided graph structure if we only count edges pointing *to* it. Let's re-calculate indegrees based on graph values.)
    # Graph values: 0:[2,3,4], 1:[2,7], 2:[5], 3:[5,7], 4:[7], 5:[6], 6:[7], 7:[]
    # Indegrees:
    # 0: 0
    # 1: 0
    # 2: 2 (from 0, 1)
    # 3: 1 (from 0)
    # 4: 1 (from 0)
    # 5: 2 (from 2, 3)
    # 6: 1 (from 5)
    # 7: 3 (from 1, 3, 4, 6 - wait, 7 is pointed to by 1, 3, 4, 6? No, 1->7, 3->7, 4->7, 6->7. So indegree[7] = 4)
    # Let's re-run the logic mentally:
    # Start queue: [0, 1]
    # Pop 0. Update neighbors 2, 3, 4.
    #   indegree[2] = 1. long_dist[2] = max(1, 1+1=2)
    #   indegree[3] = 0. long_dist[3] = max(1, 1+1=2). Queue.append(3)
    #   indegree[4] = 0. long_dist[4] = max(1, 1+1=2). Queue.append(4)
    # Queue: [1, 3, 4]
    # Pop 1. Update neighbors 2, 7.
    #   indegree[2] = 0. long_dist[2] = max(2, 1+1=2). Queue.append(2)
    #   indegree[7] = 3. long_dist[7] = max(1, 1+1=2)
    # Queue: [3, 4, 2]
    # Pop 3. Update neighbors 5, 7.
    #   indegree[5] = 1. long_dist[5] = max(1, 2+1=3)
    #   indegree[7] = 2. long_dist[7] = max(2, 2+1=3)
    # Queue: [4, 2]
    # Pop 4. Update neighbor 7.
    #   indegree[7] = 1. long_dist[7] = max(3, 2+1=3)
    # Queue: [2]
    # Pop 2. Update neighbor 5.
    #