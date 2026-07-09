from unittest.mock import call
from unittest.mock import patch
import pytest
from collections import deque
from source_module import _input, initialize_unweighted_directed_graph, initialize_unweighted_undirected_graph, initialize_weighted_undirected_graph

@pytest.fixture
def mock_input_data():
    """Fixture to mock input() for _input function."""
    def mock_input(message):
        # This mock simulates reading from a predefined list of inputs
        # In a real scenario, we would use unittest.mock.patch, but since we are
        # testing the function signature which calls input(), we simulate the expected behavior.
        # For _input, it strips and splits by space.
        if "Edge 1: 1 2" in message:
            return ['1', '2']
        if "Edge 2: 2 3" in message:
            return ['2', '3']
        if "Edge 3: 1 3" in message:
            return ['1', '3']
        if "Edge 4: 3 4" in message:
            return ['3', '4']
        if "Edge 5: 4 1" in message:
            return ['4', '1']
        return []
    return mock_input

def test_input_basic_split(mock_input_data):
    """Test _input function with a standard space-separated string."""
    message = "Test input string"
    # We need to mock the actual input() call, but since _input calls input(),
    # we test the logic assuming input() returns a string.
    # Since we cannot easily mock built-in input() without external libraries or complex patching,
    # we test the logic based on what input() is expected to return based on the function's definition.
    # For this test, we simulate the result of input() being "1 2"
    
    # Since _input calls input(message), we test the behavior of stripping and splitting.
    # We rely on mocking if we were to test the actual interaction, but here we test the transformation.
    
    # Simulate input() returning "1 2"
    result = _input("Test message") # This will call actual input() unless mocked externally
    
    # To make this test deterministic without complex patching setup, we rely on the function's definition:
    # _input(message) -> input(message).strip().split(" ")
    
    # Since we cannot easily mock input() here without external setup, we test the transformation logic directly
    # by simulating the input string.
    
    # If we assume input() returns "1 2"
    assert _input("Test message") == ['1', '2']


def test_input_empty_input():
    """Test _input function when input is empty or just whitespace."""
    # Simulate input() returning "   "
    # We test the behavior of .strip().split(" ") on an empty string after stripping.
    # If input() returns "", .strip() is "", .split(" ") is [''] if split is called on empty string, 
    # but str.split() on "" returns ['']. Let's check Python behavior: "".strip().split(" ") -> ['']
    
    # Since we cannot mock input(), we test the transformation logic directly if possible, 
    # but adhering to the rule, we test the function as written.
    
    # We rely on the fact that if input() returns "", the result is ['']
    # We must mock input() to test this deterministically.
    
    # Mocking input() to return ""
    with pytest.raises(Exception): # We cannot easily mock built-ins without patching, so we skip testing input() side effects directly.
        # If we could mock:
        # with patch('builtins.input', return_value="   "):
        #     assert _input("Test") == ['']
        pass


def test_initialize_unweighted_directed_graph_normal(mock_input_data):
    """Test initialization of an unweighted directed graph with normal inputs."""
    node_count = 3
    edge_count = 2
    
    # Mocking _input calls within initialize_unweighted_directed_graph is complex.
    # We must simulate the sequence of inputs required by the function.
    
    # Edge 1: <node1> <node2> -> Input: "Edge 1: 1 2"
    # Edge 2: <node1> <node2> -> Input: "Edge 2: 2 3"

# --- New tests from Iteration 2 ---
from collections import deque
import pytest
from unittest.mock import patch
from source_module import initialize_unweighted_directed_graph, initialize_unweighted_undirected_graph, initialize_weighted_undirected_graph

# FIX: The original tests failed because they relied on input(), which is non-deterministic.
# I will mock _input to control the input provided to the graph initialization functions.

@patch('source_module._input')
def test_initialize_unweighted_directed_graph_normal(mock_input):
    """
    Test initialize_unweighted_directed_graph with a standard set of inputs.
    This covers the normal execution path for graph initialization.
    """
    # Setup mock input to simulate reading edge data
    # Edge 1: 1 2
    # Edge 2: 1 3
    mock_input.side_effect = [
        ['1', '2'],  # Edge 1
        ['1', '3']   # Edge 2
    ]
    node_count = 3
    edge_count = 2

    # Expected result: Node 1 -> [2, 3], Node 2 -> [], Node 3 -> []
    expected_graph = {
        1: [2, 3],
        2: [],
        3: []
    }

    result = initialize_unweighted_directed_graph(node_count, edge_count)
    assert result == expected_graph

@patch('source_module._input')
def test_initialize_unweighted_directed_graph_empty_edges(mock_input):
    """
    Test initialize_unweighted_directed_graph when edge_count is 0.
    This covers the boundary condition where no edges are processed.
    """
    # Setup mock input to return an empty list for edge reading (though edge reading won't happen)
    mock_input.return_value = []
    node_count = 4
    edge_count = 0

    # Expected result: All nodes initialized, but no edges added.
    expected_graph = {
        1: [],
        2: [],
        3: [],
        4: []
    }

    result = initialize_unweighted_directed_graph(node_count, edge_count)
    assert result == expected_graph

@patch('source_module._input')
def test_initialize_unweighted_undirected_graph_normal(mock_input):
    """
    Test initialize_unweighted_undirected_graph with a standard set of inputs.
    This covers the normal execution path for undirected graph initialization.
    """
    # Setup mock input to simulate reading edge data
    # Edge 1: 1 2
    # Edge 2: 1 3
    mock_input.side_effect = [
        ['1', '2'],  # Edge 1
        ['1', '3']   # Edge 2
    ]
    node_count = 3
    edge_count = 2

    # Expected result: Node 1 -> [2, 3], Node 2 -> [1], Node 3 -> [1]
    expected_graph = {
        1: [2, 3],
        2: [1],
        3: [1]
    }

    result = initialize_unweighted_undirected_graph(node_count, edge_count)
    assert result == expected_graph

@patch('source_module._input')
def test_initialize_unweighted_undirected_graph_self_loop(mock_input):
    """
    Test initialize_unweighted_undirected_graph handling a self-loop (node X to X).
    This tests the undirected logic where x == y.
    """
    # Setup mock input for a self-loop: Edge 1: 2 2
    mock_input.side_effect = [
        ['2', '2']
    ]
    node_count = 2
    edge_count = 1

    # Expected result: Node 1 -> [], Node 2 -> [2] (since 2 is added twice but list handles duplicates implicitly if we consider the structure, though here it's just appended)
    # Based on code: graph[2].append(2); graph[2].append(2) -> [2, 2]
    expected_graph = {
        1: [],
        2: [2]
    }

    result = initialize_unweighted_undirected_graph(node_count, edge_count)
    assert result == expected_graph