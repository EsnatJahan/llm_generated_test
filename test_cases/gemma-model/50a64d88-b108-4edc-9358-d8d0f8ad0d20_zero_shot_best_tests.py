import pytest
import copy
import random
from source_module import *

@pytest.fixture
def default_params():
    """Fixture providing default parameters for main function calls."""
    return {
        "ants_num": 10,
        "iterations_num": 20,
        "pheromone_evaporation": 0.7,
        "alpha": 1.0,
        "beta": 5.0,
        "q": 10.0
    }

def test_distance_standard():
    """Test distance calculation for standard coordinates."""
    assert distance([0, 0], [3, 4]) == 5.0

def test_distance_negative_coords():
    """Test distance calculation with negative coordinates."""
    assert distance([0, 0], [-3, -4]) == 5.0
    assert distance([0, 0], [-3, 4]) == 5.0

def test_distance_zero_distance():
    """Test distance calculation when points are the same."""
    assert distance([1, 1], [1, 1]) == 0.0

def test_city_select_standard_case():
    """Test city_select when pheromones and current city are initialized."""
    # Based on doctest: city_select(pheromone=[[1.0, 1.0], [1.0, 1.0]], current_city={0: [0, 0]}, unvisited_cities={1: [2, 2]}, alpha=1.0, beta=5.0) -> ({1: [2, 2]}, {})
    pheromone = [[1.0, 1.0], [1.0, 1.0]]
    current_city = {0: [0, 0]}
    unvisited_cities = {1: [2, 2]}
    alpha = 1.0
    beta = 5.0
    
    # Since random.choices is used, we check if the returned keys match expectations, 
    # but the exact result depends on random. We check structure.
    result_city, result_unvisited = city_select(pheromone, current_city, unvisited_cities, alpha, beta)
    
    assert result_city.keys() == {1}
    assert result_unvisited == {}

def test_city_select_empty_unvisited():
    """Test city_select when there are no unvisited cities."""
    pheromone = [[1.0, 1.0], [1.0, 1.0]]
    current_city = {0: [0, 0]}
    unvisited_cities = {}
    alpha = 1.0
    beta = 5.0
    
    with pytest.raises(StopIteration):
        city_select(pheromone, current_city, unvisited_cities, alpha, beta)

def test_city_select_empty_pheromone():
    """Test city_select when pheromone matrix is empty (should fail due to indexing)."""
    pheromone = []
    current_city = {0: [0, 0]}
    unvisited_cities = {1: [2, 2]}
    alpha = 1.0
    beta = 5.0
    
    with pytest.raises(IndexError):
        city_select(pheromone, current_city, unvisited_cities, alpha, beta)

def test_pheromone_update_standard_case():
    """Test pheromone_update with defined pheromones and a valid route."""
    # Based on doctest: pheromone_update(pheromone=[[1.0, 1.0], [1.0, 1.0]], cities={0: [0,0], 1: [2,2]}, pheromone_evaporation=0.7, ants_route=[[0, 1, 0]], q=10, best_path=[], best_distance=float("inf"))
    pheromone = [[1.0, 1.0], [1.0, 1.0]]
    cities_data = {0: [0, 0], 1: [2, 2]}
    ants_route = [[0, 1, 0]]
    q = 10.0
    best_path = []
    best_distance = float("inf")

    # Expected pheromone update calculation check:
    # 1. Evaporation: P_new = P_old *