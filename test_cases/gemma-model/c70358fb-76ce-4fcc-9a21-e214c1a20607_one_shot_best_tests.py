from unittest.mock import call
import pytest
from source_module import topological_sort

# Define the graph structure available in the source module context for testing
edges = {
    "a": ["c", "b"],
    "b": ["d", "e"],
    "c": [],
    "d": [],
    "e": [],
}
vertices = ["a", "b", "c", "d", "e"]

def test_topological_sort_starting_from_a():
    """Test topological sort starting from vertex 'a'."""
    # Initial call: start='a', visited=[], sort=[]
    # Expected order depends on traversal order. 'a' -> 'c' or 'b'.
    # If 'a' -> 'c' -> 'b' -> 'd' -> 'e' -> 'a' (cycle check needed, but graph is DAG)
    # Possible valid sorts: ['a', 'c', 'b', 'd', 'e'] or ['a', 'b', 'd', 'e', 'c']
    
    # Since the implementation iterates through neighbors and recursively calls, 
    # the order depends on the order neighbors are processed (which is based on the list in edges).
    # edges["a"] = ["c", "b"]. 'c' is processed first.
    # a -> c (c has no neighbors) -> sort=['c']
    # Back to a, process next neighbor 'b'.
    # a -> b -> d (d has no neighbors) -> sort=['c', 'd']
    # Back to b, process next neighbor 'e'.
    # b -> e (e has no neighbors) -> sort=['c', 'd', 'e']
    # Back to b, all neighbors done. sort=['c', 'd', 'e', 'b']
    # Back to a, all neighbors done. sort=['c', 'd', 'e', 'b', 'a']
    
    expected_sort = ['c', 'd', 'e', 'b', 'a']
    result = topological_sort("a", [], [])
    assert result == expected_sort

def test_topological_sort_starting_from_c_isolated():
    """Test topological sort starting from an isolated vertex 'c'."""
    # 'c' has no outgoing edges. It should be added to sort, and then the loop checks for unvisited vertices.
    # Since 'c' is visited, the loop should eventually pick up 'a' if it hasn't been visited yet.
    # The implementation logic seems to handle the case where the initial path doesn't cover all vertices.
    
    # Start 'c'. visited=['c']. Neighbors=[]. sort=['c'].
    # len(visited)=1, len(vertices)=5. Loop runs. Picks 'a'.
    # topological_sort("a", ['c'], ['c']) -> returns ['c', 'd', 'e', 'b', 'a'] (based on previous test logic)
    
    result = topological_sort("c", [], [])
    # The result will be the sort from 'a' prepended/modified by the initial call structure.
    # Since the implementation modifies 'sort' in place across recursive calls, we expect the full sort.
    expected_sort = ['c', 'd', 'e', 'b', 'a']
    assert result == expected_sort

def test_topological_sort_starting_from_e_sink():
    """Test topological sort starting from a sink vertex 'e'."""
    # Start 'e'. visited=['e']. Neighbors=[]. sort=['e'].
    # len(visited)=1, len(vertices)=5. Loop runs. Picks 'a'.
    # This should yield the same full sort as starting from 'a' if the logic correctly handles the fallback.
    
    result = topological_sort("e", [], [])
    expected_sort = ['c', 'd', 'e', 'b', 'a']
    assert result == expected_sort

def test_topological_sort_starting_from_b():
    """Test topological sort starting from vertex 'b'."""
    # Start 'b'. visited=['b']. Neighbors=['d', 'e']. 'd' is processed first.
    # b -> d (d has no neighbors) -> sort=['d']
    # Back to b, process next neighbor 'e'.
    # b -> e (e has no neighbors) -> sort=['d', 'e']
    # Back to b, all neighbors done. sort=['d', 'e', 'b']
    # len(visited)=3, len(