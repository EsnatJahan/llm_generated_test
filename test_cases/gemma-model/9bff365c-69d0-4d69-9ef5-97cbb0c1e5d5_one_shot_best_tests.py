import collections
import pytest
from source_module import UndirectedGraphNode, clone_graph1, clone_graph2, clone_graph, dfs

@pytest.fixture
def node_a():
    """Fixture for a base node A."""
    return UndirectedGraphNode(label=0)

@pytest.fixture
def node_b():
    """Fixture for a base node B."""
    return UndirectedGraphNode(label=1)

@pytest.fixture
def node_c():
    """Fixture for a base node C."""
    return UndirectedGraphNode(label=2)

def test_undirected_graph_node_init(node_a):
    """Test initialization of UndirectedGraphNode."""
    assert node_a.label == 0
    assert node_a.neighbors == []

def test_shallow_copy(node_a):
    """Test the shallow_copy method returns a new node with the same label."""
    node_a_copy = node_a.shallow_copy()
    assert isinstance(node_a_copy, UndirectedGraphNode)
    assert node_a_copy.label == node_a.label
    # Ensure it's a different object
    assert node_a_copy is not node_a

def test_add_neighbor(node_a, node_b):
    """Test adding a neighbor to a node."""
    node_a.add_neighbor(node_b)
    assert node_b in node_a.neighbors
    assert len(node_a.neighbors) == 1

def test_clone_graph1_empty_node():
    """Test clone_graph1 with a None input."""
    assert clone_graph1(None) is None

def test_clone_graph1_single_node():
    """Test clone_graph1 with a single node (no neighbors)."""
    node = UndirectedGraphNode(label=10)
    result = clone_graph1(node)
    assert result is not None
    assert result.label == 10
    assert result.neighbors == []

def test_clone_graph1_simple_connection(node_a, node_b):
    """Test clone_graph1 with a simple connection A -> B."""
    node_a.add_neighbor(node_b)
    
    # clone_graph1 should return a copy of node_a
    result = clone_graph1(node_a)
    assert result is not None
    assert result.label == 0
    assert len(result.neighbors) == 1
    
    # The neighbor in the copy should be a copy of node_b
    neighbor_of_copy = result.neighbors[0]
    assert isinstance(neighbor_of_copy, UndirectedGraphNode)
    assert neighbor_of_copy.label == 1
    assert neighbor_of_copy is not node_b

def test_clone_graph1_complex_graph(node_a, node_b, node_c):
    """Test clone_graph1 with a graph structure: A -> B, A -> C, B -> C."""
    node_a.add_neighbor(node_b)
    node_a.add_neighbor(node_c)
    node_b.add_neighbor(node_c)
    
    result = clone_graph1(node_a)
    
    assert result is not None
    assert result.label == 0
    assert len(result.neighbors) == 2
    
    # Check neighbors of result (A's neighbors)
    neighbors = {n.label for n in result.neighbors}
    assert {1, 2} == neighbors
    
    # Check that the cloned neighbors are distinct nodes
    neighbor_b_copy = next(n for n in result.neighbors if n.label == 1)
    neighbor_c_copy = next(n for n in result.neighbors if n.label == 2)
    
    assert neighbor_b_copy.label == 1
    assert neighbor_c_copy.label == 2
    assert neighbor_b_copy is not node_b
    assert neighbor_c_copy is not node_c

def test_clone_graph2_empty_node():
    """Test clone_graph2 with a None input."""
    assert clone_graph2(None) is None

def test_clone_graph2_single_node():
    """Test clone_graph2 with a single node (no neighbors)."""