import pytest
from source_module import equilibrium_index

def test_equilibrium_index_example_case():
    """Test the provided example case: [-7, 1, 5, 2, -4, 3, 0] should return 3."""
    arr = [-7, 1, 5, 2, -4, 3, 0]
    # Index 3: Left sum = -7 + 1 + 5 = -1. Right sum = -4 + 3 + 0 = -1.
    assert equilibrium_index(arr) == 3

def test_equilibrium_index_all_equal_elements():
    """Test case where all elements are equal: [1, 1, 1, 1, 1] should return 2."""
    arr = [1, 1, 1, 1, 1]
    # Index 2: Left sum = 1 + 1 = 2. Total sum = 5. Remaining sum (right) = 3. Wait, let's trace the function logic.
    # Initial total_sum = 5.
    # i=0, value=1: total_sum = 4. left_sum=0. 0 != 4. left_sum = 1.
    # i=1, value=1: total_sum = 3. left_sum=1. 1 != 3. left_sum = 2.
    # i=2, value=1: total_sum = 2. left_sum=2. 2 == 2. Return 2.
    assert equilibrium_index(arr) == 2

def test_equilibrium_index_no_equilibrium_index_increasing():
    """Test case where the array is strictly increasing: [1, 2, 3, 4, 5] should return -1."""
    arr = [1, 2, 3, 4, 5]
    # Total sum = 15
    # i=0, val=1: total_sum=14. left_sum=0. 0 != 14. left_sum=1.
    # i=1, val=2: total_sum=12. left_sum=1. 1 != 12. left_sum=3.
    # i=2, val=3: total_sum=9. left_sum=3. 3 != 9. left_sum=6.
    # i=3, val=4: total_sum=5. left_sum=6. 6 != 5. left_sum=10.
    # i=4, val=5: total_sum=0. left_sum=10. 10 != 0. left_sum=15.
    assert equilibrium_index(arr) == -1

def test_equilibrium_index_no_equilibrium_index_decreasing():
    """Test case where the array is strictly decreasing: [5, 4, 3, 2, 1] should return -1."""
    arr = [5, 4, 3, 2, 1]
    # Total sum = 15
    # i=0, val=5: total_sum=10. left_sum=0. 0 != 10. left_sum=5.
    # i=1, val=4: total_sum=6. left_sum=5. 5 != 6. left_sum=9.
    # i=2, val=3: total_sum=3. left_sum=9. 9 != 3. left_sum=12.
    # i=3, val=2: total_sum=1. left_sum=12. 12 != 1. left_sum=14.
    # i=4, val=1: total_sum=0. left_sum=14. 14 != 0. left_sum=15.
    assert equilibrium_index(arr) == -1

def test_equilibrium_index_single_element():
    """Test case with a single element array: [10] should return 0."""
    arr = [10]
    # Total sum = 10
    # i=0, val=10: total_sum=0. left_sum=0. 0 == 0. Return 0.
    assert equilibrium_index(arr) == 0