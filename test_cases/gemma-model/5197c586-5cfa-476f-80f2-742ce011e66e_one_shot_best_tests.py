import copy
import argparse
import pytest
from source_module import generate_neighbours, generate_first_solution, find_neighborhood, tabu_search, main

@pytest.fixture
def sample_graph_content(tmp_path):
    """Fixture to create a sample graph file content."""
    file_path = tmp_path / "graph.txt"
    content = (
        "a b 10\n"
        "a c 15\n"
        "a d 20\n"
        "b c 3\n"
        "b d 12\n"
        "c d 8\n"
    )
    file_path.write_text(content)
    return str(file_path)

@pytest.fixture
def sample_dict_of_neighbours(sample_graph_content):
    """Fixture to generate the dictionary of neighbours from the sample graph."""
    return generate_neighbours(sample_graph_content)

def test_generate_neighbours_basic(sample_graph_content):
    """Tests if generate_neighbours correctly parses a simple graph file."""
    expected = {
        'a': [['b', '10'], ['c', '15'], ['d', '20']],
        'b': [['a', '10'], ['c', '3'], ['d', '12']],
        'c': [['a', '15'], ['b', '3'], ['d', '8']],
        'd': [['a', '20'], ['b', '12'], ['c', '8']]
    }
    result = generate_neighbours(sample_graph_content)
    assert result == expected

def test_generate_neighbours_empty_file():
    """Tests generate_neighbours with an empty file."""
    empty_path = "/tmp/empty_graph.txt"
    with open(empty_path, 'w') as f:
        pass
    result = generate_neighbours(empty_path)
    assert result == {}

def test_generate_neighbours_duplicate_entries(sample_graph_content):
    """Tests generate_neighbours handles potential duplicate entries (though format implies uniqueness)."""
    # The implementation handles adding entries even if the node is already present,
    # which might lead to duplicate neighbor entries if the input file is malformed
    # according to the strict rule, but we test based on the code's behavior.
    # Based on the provided code logic, if a line is processed, it adds connections
    # for both nodes involved in that line.
    
    # Let's create a file that tests the logic where a node appears multiple times as the first element.
    duplicate_content = (
        "a b 10\n"
        "a c 15\n"
        "a b 11\n" # Duplicate connection for 'a'
    )
    duplicate_path = tmp_path / "duplicate_graph.txt"
    duplicate_path.write_text(duplicate_content)
    
    result = generate_neighbours(str(duplicate_path))
    
    # Expected behavior based on code:
    # Line 1 ("a b 10"): dict['a'] = [['b', '10']], dict['b'] = [['a', '10']]
    # Line 2 ("a c 15"): dict['a'] = [['b', '10'], ['c', '15']], dict['c'] = [['a', '15']]
    # Line 3 ("a b 11"): dict['a'] = [['b', '10'], ['c', '15'], ['b', '11']], dict['b'] = [['a', '10'], ['a', '11']]
    
    expected = {
        'a': [['b', '10'], ['c', '15'], ['b', '11']],
        'b': [['a', '10'], ['a', '11']]
    }
    assert result == expected


def test_generate_first_solution_basic(sample_dict_of_neighbours):
    """Tests generate_first_solution with a simple graph structure."""
    # We need a file path for generate_first_solution to read the start node.
    file_path = "/tmp/first_solution_test.txt"
    with open(file_path, 'w') as f:
        f.write("a\n") # Start node is 'a'
    
    # Using the sample graph structure defined in sample_graph_