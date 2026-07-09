import collections
import pytest
from source_module import UndirectedGraphNode, clone_graph1, clone_graph2, clone_graph, dfs

def test_undirected_graph_node_init():
    """Test the initialization of UndirectedGraphNode."""
    node = UndirectedGraphNode("A")
    assert node.label == "A"
    assert node.neighbors == []

def test_undirected_graph_node_shallow_copy():
    """Test the shallow_copy method of UndirectedGraphNode."""
    original_node = UndirectedGraphNode("B")
    copied_node = original_node.shallow_copy()
    
    assert copied_node.label == "B"
    # Check that they are different objects (shallow copy)
    assert original_node is not copied_node
    assert copied_node.neighbors == []

def test_undirected_graph_node_add_neighbor():
    """Test the add_neighbor method of UndirectedGraphNode."""
    node = UndirectedGraphNode("C")
    neighbor1 = UndirectedGraphNode("D")
    neighbor2 = UndirectedGraphNode("E")
    
    node.add_neighbor(neighbor1)
    assert len(node.neighbors) == 1
    assert node.neighbors[0] is neighbor1
    
    node.add_neighbor(neighbor2)
    assert len(node.neighbors) == 2
    assert node.neighbors[1] is neighbor2

def test_clone_graph1_empty_node():
    """Test clone_graph1 when given an empty node."""
    node = None
    result = clone_graph1(node)
    assert result is None

def test_clone_graph1_single_node():
    """Test clone_graph1 with a single node (no neighbors)."""
    node1 = UndirectedGraphNode(0)
    result = clone_graph1(node1)
    
    assert result is not None
    assert result.label == 0
    assert result.neighbors == []

def test_clone_graph1_simple_graph():
    """Test clone_graph1 on a simple graph structure."""
    # Graph: 0 -- 1
    node0 = UndirectedGraphNode(0)
    node1 = UndirectedGraphNode(1)
    
    node0.add_neighbor(node1)
    node1.add_neighbor(node0) # Ensure it's undirected for testing purposes
    
    result = clone_graph1(node0)
    
    assert result is not None
    assert result.label == 0
    assert len(result.neighbors) == 1
    assert result.neighbors[0].label == 1
    
    # Check that the cloned node's neighbor points to a newly created node
    assert result.neighbors[0] is not node1

def test_clone_graph1_self_loop_handling():
    """Test clone_graph1 handling of self-loops (a node is its own neighbor)."""
    # Graph: 0 -- 0 (Self-loop)
    node0 = UndirectedGraphNode(0)
    node0.add_neighbor(node0)
    
    result = clone_graph1(node0)
    
    assert result is not None
    assert result.label == 0
    # In the implementation, if neighbor is in dic, it adds dic[neighbor] to node.neighbors
    # Since node0 is in dic, it adds result to result.neighbors
    assert len(result.neighbors) == 1
    assert result.neighbors[0] is result # Neighbor points to itself in the clone

def test_clone_graph2_empty_node():
    """Test clone_graph2 when given an empty node."""
    node = None
    result = clone_graph2(node)
    assert result is None

def test_clone_graph2_single_node():
    """Test clone_graph2 with a single node (no neighbors)."""
    node1 = UndirectedGraphNode(1)
    result = clone_graph2(node1)
    
    assert result is not None
    assert result.label == 1
    assert result.neighbors == []

def test_clone_graph2_simple_graph():
    """Test clone_graph2 on a simple graph structure."""
    # Graph: 0 -- 1
    node0 = UndirectedGraphNode(0)
    node1 = UndirectedGraphNode(1)