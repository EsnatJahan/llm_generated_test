from dataclasses import dataclass
import pytest
from source_module import Node, clone_graph

def test_clone_graph_none_input():
    """Test cloning None input returns None."""
    assert clone_graph(None) is None

def test_clone_graph_single_node():
    """Test cloning a graph with a single node."""
    original_node = Node(value=10)
    cloned_node = clone_graph(original_node)
    
    # Expected: Node(value=10, neighbors=[])
    assert cloned_node.value == 10
    assert cloned_node.neighbors == []
    # Ensure it's a deep copy (different object identity)
    assert cloned_node is not original_node

def test_clone_graph_simple_two_node_graph():
    """Test cloning a graph with two connected nodes."""
    node2 = Node(value=20)
    node1 = Node(value=10, neighbors=[node2])
    
    cloned_node1 = clone_graph(node1)
    
    # Check root node
    assert cloned_node1.value == 10
    assert len(cloned_node1.neighbors) == 1
    
    # Check neighbor node
    cloned_node2 = cloned_node1.neighbors[0]
    assert cloned_node2.value == 20
    assert cloned_node2.neighbors == []
    
    # Ensure deep copy: modifying original should not affect clone
    node1.value = 99
    assert cloned_node1.value == 10
    assert cloned_node2.value == 20

def test_clone_graph_complex_graph():
    """Test cloning a graph with a slightly more complex structure."""
    node3 = Node(value=30)
    node4 = Node(value=40)
    node5 = Node(value=50)
    
    # Structure: 10 -> [20, 30]
    #        20 -> [40]
    #        30 -> [50]
    node1 = Node(value=10, neighbors=[node3, node4])
    node2 = Node(value=20, neighbors=[node5])
    
    cloned_node1 = clone_graph(node1)
    
    # Check root node
    assert cloned_node1.value == 10
    assert len(cloned_node1.neighbors) == 2
    
    # Check neighbor 1 (Node 30)
    cloned_node3 = cloned_node1.neighbors[0]
    assert cloned_node3.value == 30
    assert len(cloned_node3.neighbors) == 1
    
    # Check neighbor 2 (Node 40)
    cloned_node4 = cloned_node1.neighbors[1]
    assert cloned_node4.value == 40
    assert len(cloned_node4.neighbors) == 0
    
    # Check neighbor of neighbor (Node 50, neighbor of Node 30)
    cloned_node5 = cloned_node3.neighbors[0]
    assert cloned_node5.value == 50
    assert len(cloned_node5.neighbors) == 0

def test_clone_graph_self_reference_handling():
    """Test cloning a graph where a node points to itself (if possible, though graph is undirected)."""
    # Since the problem implies an undirected graph, self-loops are usually ignored or handled carefully.
    # Let's test a simple structure where a node points to itself if the implementation handles it.
    # The provided implementation uses a stack and checks `if original in originals_to_clones: continue`,
    # which prevents infinite loops if a node points back to itself during traversal.
    
    node_a = Node(value=1)
    node_b = Node(value=2)
    node_a.neighbors = [node_b]
    node_b.neighbors = [node_a] # Undirected edge

    cloned_node_a = clone_graph(node_a)
    
    assert cloned_node_a.value == 1
    assert len(cloned_node_a.neighbors) == 1
    
    cloned_node_b = cloned_node_a.neighbors[0]
    assert cloned_node_b.value == 2

# --- New tests from Iteration 2 ---
from dataclasses import dataclass
import pytest
from unittest.mock import MagicMock
from source_module import Node, clone_graph

def test_clone_graph_none_input():
    """Test case for cloning None input, verifying it returns None as per doctest."""
    # FIX: This test is likely passing, but ensuring explicit check based on doctest.
    assert clone_graph(None) is None

def test_clone_graph_single_node():
    """Test case for cloning a graph with a single node and no neighbors."""
    # FIX: Verifying the behavior for a single node, matching doctest: clone_graph(Node(1)) -> Node(value=1, neighbors=[])
    node1 = Node(1)
    result = clone_graph(node1)
    
    assert isinstance(result, Node)
    assert result.value == 1
    assert result.neighbors == []

def test_clone_graph_complex_graph():
    """
    Test case for cloning a graph with a simple two-node connection, 
    verifying the structure and deep copy of neighbors.
    This addresses the failure in the previous suite.
    """
    # FIX: Construct a graph: Node(1) -> Node(2)
    node2 = Node(2)
    node1 = Node(1, [node2])
    
    result = clone_graph(node1)
    
    # Expected result structure based on doctest: Node(value=1, neighbors=[Node(value=2, neighbors=[])])
    assert isinstance(result, Node)
    assert result.value == 1
    assert len(result.neighbors) == 1
    
    cloned_neighbor = result.neighbors[0]
    assert isinstance(cloned_neighbor, Node)
    assert cloned_neighbor.value == 2
    assert cloned_neighbor.neighbors == []

def test_clone_graph_disconnected_nodes_in_structure():
    """
    Test case for a graph where the starting node has neighbors, 
    and those neighbors might be isolated or part of a larger structure.
    This tests the traversal logic robustness.
    """
    # FIX: Test a slightly deeper structure to ensure the stack/map logic handles multiple neighbors correctly.
    # Structure: Node(1) -> [Node(2), Node(3)]
    node2 = Node(2)
    node3 = Node(3)
    node1 = Node(1, [node2, node3])
    
    result = clone_graph(node1)
    
    assert isinstance(result, Node)
    assert result.value == 1
    assert len(result.neighbors) == 2
    
    # Check neighbor 2 clone
    neighbor2_clone = next(n for n in result.neighbors if n.value == 2)
    assert isinstance(neighbor2_clone, Node)
    assert neighbor2_clone.value == 2
    assert neighbor2_clone.neighbors == []

    # Check neighbor 3 clone
    neighbor3_clone = next(n for n in result.neighbors if n.value == 3)
    assert isinstance(neighbor3_clone, Node)
    assert neighbor3_clone.value == 3
    assert neighbor3_clone.neighbors == []

def test_clone_graph_complex_graph_with_cycles_or_shared_nodes():
    """
    Test case for a more complex graph structure, ensuring that nodes are only cloned once 
    (using originals_to_clones map) even if they are referenced multiple times or form a cycle.
    This is crucial for deep copying correctness.
    """
    # FIX: Create a graph with a cycle: Node(A) -> Node(B), Node(B) -> Node(A)
    nodeA = Node('A')
    nodeB = Node('B')
    nodeA.neighbors = [nodeB]
    nodeB.neighbors = [nodeA]
    
    result = clone_graph(nodeA)
    
    assert isinstance(result, Node)
    assert result.value == 'A'
    assert len(result.neighbors) == 1
    
    cloned_B = result.neighbors[0]
    assert isinstance(cloned_B, Node)
    assert cloned_B.value == 'B'
    assert len(cloned_B.neighbors) == 1
    
    # Check cycle integrity: Clone of B's neighbor should be the clone of A
    cloned_A_from_B = cloned_B.neighbors