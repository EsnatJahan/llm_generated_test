import copy
import argparse
import pytest
from source_module import generate_neighbours, generate_first_solution, find_neighborhood, tabu_search, main

@pytest.fixture
def sample_graph_content(tmp_path):
    """Fixture to create a sample graph file."""
    file_path = tmp_path / "graph.txt"
    content = [
        "a b 20",
        "a c 18",
        "a d 22",
        "a e 26",
        "b c 10",
        "b d 11",
        "b e 12",
        "c d 23",
        "c e 24",
        "d e 40"
    ]
    file_path.write_text("\n".join(content))
    return str(file_path)

@pytest.fixture
def sample_dict_of_neighbours(sample_graph_content):
    """Fixture to generate the dictionary of neighbours from the sample graph."""
    return generate_neighbours(sample_graph_content)

def test_generate_neighbours_basic(sample_graph_content):
    """Test generate_neighbours with a standard graph structure."""
    result = generate_neighbours(sample_graph_content)
    
    # Check if all nodes are present as keys
    assert set(result.keys()) == {'a', 'b', 'c', 'd', 'e'}
    
    # Check neighbors for 'a'
    assert result['a'] == [['b', '20'], ['c', '18'], ['d', '22'], ['e', '26']]
    
    # Check neighbors for 'c' (checking bidirectional structure)
    assert result['c'] == [['a', '18'], ['b', '10'], ['d', '23'], ['e', '24']]
    
    # Check neighbors for 'e'
    assert result['e'] == [['a', '26'], ['b', '12'], ['c', '24'], ['d', '40']]

def test_generate_neighbours_empty_file(tmp_path):
    """Test generate_neighbours when the input file is empty."""
    file_path = tmp_path / "empty_graph.txt"
    file_path.write_text("")
    
    result = generate_neighbours(str(file_path))
    assert result == {}

def test_generate_neighbours_single_node(tmp_path):
    """Test generate_neighbours with a file containing only one node (no edges)."""
    file_path = tmp_path / "single_node.txt"
    file_path.write_text("x y 10") # This will create an edge, let's test a node with no connections explicitly
    
    # Test case where only one line exists, creating one connection
    file_path.write_text("x y 10")
    result = generate_neighbours(str(file_path))
    assert result == {'x': [['y', '10']], 'y': [['x', '10']]}

def test_generate_first_solution_logic(sample_dict_of_neighbours):
    """Test generate_first_solution based on the logic described (nearest neighbor heuristic)."""
    # We need a path file for generate_first_solution to read the start node.
    # Since generate_first_solution reads the file again to get the start node,
    # we create a minimal file.
    path = "start_node.txt"
    with open(path, 'w') as f:
        f.write("a\n") # Start node is 'a'
        
    # Using the sample graph structure derived from sample_graph_content
    first_solution, distance = generate_first_solution(path, sample_dict_of_neighbours)
    
    # Based on the logic: start at 'a'. Nearest unvisited neighbor is 'c' (18).
    # Path: a -> c. Current distance = 18.
    # From 'c', nearest unvisited neighbor is 'b' (10).
    # Path: a -> c -> b. Current distance = 18 + 10 = 28.
    # From 'b', nearest unvisited neighbor is 'd' (11).
    # Path: a -> c -> b -> d. Current distance = 28 + 11 = 39.
    # From 'd', nearest unvisited