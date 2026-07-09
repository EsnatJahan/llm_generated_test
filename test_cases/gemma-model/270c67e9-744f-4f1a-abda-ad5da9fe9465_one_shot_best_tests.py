from dataclasses import dataclass
import pytest
from source_module import Node, clone_graph

def test_clone_graph_none_input():
    """Test cloning None input returns None."""
    assert clone_graph(None) is None

def test_clone_graph_single_node():
    """Test cloning a graph with a single node."""
    original_node = Node(value=10)
    clone = clone_graph(original_node)
    
    # Expected result based on doctest: Node(value=1, neighbors=[]) if input was Node(1)
    # For Node(10), it should be Node(value=10, neighbors=[])
    assert isinstance(clone, Node)
    assert clone.value == 10
    assert clone.neighbors == []

def test_clone_graph_simple_two_node_graph():
    """Test cloning a graph with two connected nodes."""
    node2 = Node(value=20)
    node1 = Node(value=10, neighbors=[node2])
    
    clone = clone_graph(node1)
    
    assert isinstance(clone, Node)
    assert clone.value == 10
    assert len(clone.neighbors) == 1
    
    cloned_node2 = clone.neighbors[0]
    assert isinstance(cloned_node2, Node)
    assert cloned_node2.value == 20
    assert cloned_node2.neighbors == []

def test_clone_graph_complex_graph_with_cycles_implicit():
    """Test cloning a graph structure that might imply cycles or complex connectivity."""
    # Setup: 1 -> 2, 1 -> 3, 2 -> 1, 3 -> 1
    node2 = Node(value=2)
    node3 = Node(value=3)
    node1 = Node(value=1, neighbors=[node2, node3])
    
    # Manually add back edges to simulate a general graph structure, 
    # although the implementation handles the traversal based on neighbors list.
    node2.neighbors.append(node1)
    node3.neighbors.append(node1)
    
    clone = clone_graph(node1)
    
    assert isinstance(clone, Node)
    assert clone.value == 1
    assert len(clone.neighbors) == 2
    
    # Check neighbors of clone
    neighbor_values = sorted([n.value for n in clone.neighbors])
    assert neighbor_values == [2, 3]
    
    # Check that the cloned neighbors are distinct nodes in the clone structure
    cloned_node2 = next(n for n in clone.neighbors if n.value == 2)
    cloned_node3 = next(n for n in clone.neighbors if n.value == 3)
    
    assert isinstance(cloned_node2, Node)
    assert cloned_node2.neighbors == []
    assert isinstance(cloned_node3, Node)
    assert cloned_node3.neighbors == []

def test_clone_graph_node_with_none_neighbors():
    """Test cloning a node that explicitly has None neighbors."""
    node_with_none = Node(value=5, neighbors=None)
    clone = clone_graph(node_with_none)
    
    assert isinstance(clone, Node)
    assert clone.value == 5
    assert clone.neighbors == []

def test_clone_graph_deep_copy_integrity():
    """Test that the clone is a deep copy and modifying the clone does not affect the original."""
    node2 = Node(value=2)
    node1 = Node(value=1, neighbors=[node2])
    
    clone = clone_graph(node1)
    
    # Modify the clone's value
    clone.value = 99
    # Modify the clone's neighbor's value
    clone.neighbors[0].value = 88
    
    # Check original node
    assert node1.value == 1
    assert node1.neighbors[0].value == 2
    
    # Check clone node
    assert clone.value == 99
    assert clone.neighbors[0].value == 88

# --- New tests from Iteration 2 ---
from dataclasses import dataclass
import pytest
from unittest.mock import MagicMock
from source_module import Node, clone_graph

def test_clone_graph_none_input():
    """Test case for cloning None input, verifying it returns None as per doctest."""
    # FIX: This test is likely passing, but ensuring explicit check against doctest.
    assert clone_graph(None) is None

def test_clone_graph_single_node():
    """Test case for cloning a graph with a single node and no neighbors."""
    # FIX: This test covers the base case derived from doctest: clone_graph(Node(1)) -> Node(value=1, neighbors=[])
    node1 = Node(1)
    result = clone_graph(node1)
    
    # Tracing: The function should return the clone of the input node.
    assert isinstance(result, Node)
    assert result.value == 1
    assert result.neighbors == []

def test_clone_graph_complex_graph_with_cycles_implicit():
    """Test case for a more complex graph structure, including potential cycles or multiple neighbors, to ensure deep copy integrity."""
    # FIX: This test targets the previously failing 'complex_graph_with_cycles_implicit'.
    # We construct a graph: Node(1) -> Node(2), Node(1) -> Node(3), Node(2) -> Node(1) (cycle).
    # The clone should maintain the structure without shared references between original and clone nodes.
    
    node2 = Node(2)
    node3 = Node(3)
    
    # Setup original graph: 1 -> [2, 3], 2 -> [1], 3 -> []
    node1 = Node(1, [node2, node3])
    node2.neighbors = [node1] # Create a cycle: 1 <-> 2
    
    # Expected clone structure:
    # Clone(1) -> [Clone(2), Clone(3)]
    # Clone(2) -> [Clone(1)]
    # Clone(3) -> []
    
    result = clone_graph(node1)
    
    # Tracing: The function returns originals_to_clones[node]
    assert isinstance(result, Node)
    assert result.value == 1
    
    clone_node2 = next(n for n in result.neighbors if n.value == 2)
    clone_node3 = next(n for n in result.neighbors if n.value == 3)
    
    # Check neighbor structure for Node(1)
    assert len(result.neighbors) == 2
    assert result.neighbors[0].value == 2
    assert result.neighbors[1].value == 3
    
    # Check neighbor structure for Node(2) (which is clone_node2)
    assert len(clone_node2.neighbors) == 1
    assert clone_node2.neighbors[0].value == 1
    assert clone_node2.neighbors[0] is result # Check deep copy integrity: neighbor points back to the main clone result

def test_clone_graph_node_with_none_neighbors():
    """Test case for a node that explicitly has None neighbors, ensuring it handles the 'or []' correctly."""
    # FIX: This test covers the case where neighbors is explicitly None, testing the __post_init__ logic and the loop handling.
    node_with_none = Node(5, None)
    result = clone_graph(node_with_none)
    
    # Tracing: Should return a Node with value 5 and empty neighbors list.
    assert isinstance(result, Node)
    assert result.value == 5
    assert result.neighbors == []

def test_clone_graph_empty_graph_input():
    """Test case for cloning an empty graph (None input), ensuring robustness."""
    # FIX: Although test_clone_graph_none_input covers None, this explicitly tests the behavior when the input is None, confirming the initial guard clause.
    assert clone_graph(None) is None

def test_clone_graph_multiple_disconnected_components():
    """Test case for a graph structure where the starting node is part of a larger component, ensuring only reachable nodes are cloned."""
    # FIX: This tests if the cloning correctly handles disconnected parts if the input node is the entry point.
    # Setup: Node(1) -> Node(2). Node(3) is isolated.
    node2 = Node(2)
    node3 = Node(3)