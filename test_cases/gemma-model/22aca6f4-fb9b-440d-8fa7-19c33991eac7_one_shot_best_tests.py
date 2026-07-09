import pytest
from collections import deque
from source_module import _input, initialize_unweighted_directed_graph, initialize_unweighted_undirected_graph, initialize_weighted_undirected_graph

@pytest.fixture
def mock_input_data():
    """Fixture to mock input() calls for _input function."""
    def mock_input(message):
        # This structure simulates how _input is called and what it returns
        # We will use side_effect to control the sequence of inputs
        pass
    return mock_input

def test_input_strips_whitespace():
    """Test that _input correctly strips leading/trailing whitespace."""
    # Since _input calls input(), we need to mock input() behavior.
    # We simulate the behavior by directly calling _input with a string input
    # that mimics what input() would return before stripping and splitting.
    
    # Mocking input() is complex here because _input calls input().
    # We test the logic of _input itself by simulating the raw input string.
    
    # Test case 1: Normal input with spaces
    result1 = _input("Test message 1 2")
    assert result1 == ['Test', 'message', '1', '2']

    # Test case 2: Input with only spaces
    result2 = _input("   \t  ")
    assert result2 == []

    # Test case 3: Empty input
    result3 = _input("")
    assert result3 == []

    # Test case 4: Input with single word
    result4 = _input("SingleWord")
    assert result4 == ['SingleWord']


def test_initialize_unweighted_directed_graph_normal_case():
    """Test initialization of a directed graph with standard inputs."""
    node_count = 3
    edge_count = 2
    
    # Mocking _input calls:
    # Edge 1: 1 2
    # Edge 2: 2 3
    
    # We need to mock _input to return specific values sequentially.
    # Since we cannot easily mock input() inside _input without patching,
    # we rely on the fact that the function relies on sequential calls to _input.
    
    # For deterministic testing, we must patch _input.
    from unittest.mock import patch
    
    with patch('source_module._input', side_effect=[
        ['1', '2'],  # Edge 1
        ['2', '3']   # Edge 2
    ]):
        graph = initialize_unweighted_directed_graph(node_count, edge_count)

    # Expected graph structure:
    # Nodes are 1, 2, 3. Initialized as {1: [], 2: [], 3: []}
    # Edge 1 (1 -> 2): graph[1] = [2]
    # Edge 2 (2 -> 3): graph[2] = [3]
    expected_graph = {
        1: [2],
        2: [3],
        3: []
    }
    assert graph == expected_graph


def test_initialize_unweighted_directed_graph_zero_edges():
    """Test initialization when edge_count is zero."""
    node_count = 4
    edge_count = 0
    
    with patch('source_module._input', side_effect=[]):
        graph = initialize_unweighted_directed_graph(node_count, edge_count)
        
    # Nodes are 1, 2, 3, 4. All lists should be empty.
    expected_graph = {
        1: [],
        2: [],
        3: [],
        4: []
    }
    assert graph == expected_graph


def test_initialize_unweighted_undirected_graph_normal_case():
    """Test initialization of an undirected graph with standard inputs."""
    node_count = 3
    edge_count = 2
    
    # Mocking _input calls:
    # Edge 1: 1 2
    # Edge 2: 2 3
    
    from unittest.mock import patch
    
    with patch('source_module._input', side_effect=[
        ['1', '2'],  # Edge 1
        ['2', '3']   # Edge 2
    ]):
        graph = initialize_unweighted_undirected_graph(node_count, edge_count)

    # Expected graph structure (undirected):
    # Edge 1 (

# --- New tests from Iteration 2 ---
from collections import deque
import pytest
from unittest.mock import patch
from source_module import initialize_unweighted_directed_graph, initialize_unweighted_undirected_graph, initialize_weighted_undirected_graph

# FIX: The previous test failed because input() wasn't mocked, leading to incorrect parsing.
# I will mock _input to return specific sequences of inputs for testing graph initialization.
@patch('source_module._input')
def test_initialize_unweighted_directed_graph_normal_case(mock_input):
    """Tests initialize_unweighted_directed_graph with a standard set of inputs."""
    # Setup mock to simulate inputs for 2 nodes and 1 edge (1 -> 2)
    # Edge 1: "1 2"
    mock_input.side_effect = [
        ['1', '2'],  # Edge 1
    ]
    node_count = 2
    edge_count = 1
    
    # Expected result: {1: [2], 2: []} (Nodes are 1-indexed)
    expected = {
        1: [2],
        2: []
    }
    result = initialize_unweighted_directed_graph(node_count, edge_count)
    assert result == expected

@patch('source_module._input')
def test_initialize_unweighted_directed_graph_zero_edges(mock_input):
    """Tests initialize_unweighted_directed_graph when edge_count is zero."""
    # Setup mock to return empty list for all edge calls (though they won't be called)
    mock_input.side_effect = []
    node_count = 3
    edge_count = 0
    
    # Expected result: {1: [], 2: [], 3: []}
    expected = {
        1: [],
        2: [],
        3: []
    }
    result = initialize_unweighted_directed_graph(node_count, edge_count)
    assert result == expected

@patch('source_module._input')
def test_initialize_unweighted_undirected_graph_normal_case(mock_input):
    """Tests initialize_unweighted_undirected_graph with a standard set of inputs."""
    # Setup mock to simulate inputs for 3 nodes and 2 edges:
    # Edge 1: "1 2"
    # Edge 2: "2 3"
    mock_input.side_effect = [
        ['1', '2'],  # Edge 1
        ['2', '3'],  # Edge 2
    ]
    node_count = 3
    edge_count = 2
    
    # Expected result: {1: [2], 2: [1, 3], 3: [2]} (Order might vary based on implementation, but connectivity must be correct)
    expected = {
        1: [2],
        2: [1, 3],
        3: [2]
    }
    result = initialize_unweighted_undirected_graph(node_count, edge_count)
    # We check if the sets of neighbors match, as list order in adjacency lists can be implementation-dependent
    assert set(result[1]) == {1, 3}
    assert set(result[2]) == {2}
    assert set(result[0]) == {2}


# FIX: The previous test failed because input() wasn't mocked, leading to incorrect parsing.
# I will mock _input to return specific sequences of inputs for testing weighted graph initialization.
@patch('source_module._input')
def test_initialize_weighted_undirected_graph_normal_case(mock_input):
    """Tests initialize_weighted_undirected_graph with a standard set of inputs."""
    # Setup mock to simulate inputs for 2 nodes and 1 edge:
    # Edge 1: "1 2 10" (Node 1 -> Node 2 with weight 10)
    mock_input.side_effect = [
        ['1', '2', '10'],  # Edge 1
    ]
    node_count = 2
    edge_count = 1
    
    # Expected result: {1: [(2, 10)], 2: [(1, 10)]}
    expected = {
        1: [(2, 10)],
        2: [(1, 10)]
    }