import pytest
from source_module import build_sparse_table, query
from math import log2

def test_build_sparse_table_standard_case_long():
    """Tests build_sparse_table with a standard list of length 7."""
    number_list = [8, 1, 0, 3, 4, 9, 3]
    expected = [
        [8, 1, 0, 3, 4, 9, 3],
        [1, 0, 0, 3, 4, 3, 0],
        [0, 0, 0, 3, 0, 0, 0]
    ]
    result = build_sparse_table(number_list)
    assert result == expected

def test_build_sparse_table_standard_case_short():
    """Tests build_sparse_table with a short list of length 3."""
    number_list = [3, 1, 9]
    expected = [
        [3, 1, 9],
        [1, 1, 0]
    ]
    result = build_sparse_table(number_list)
    assert result == expected

def test_build_sparse_table_empty_list_raises_value_error():
    """Tests that build_sparse_table raises ValueError for an empty list."""
    with pytest.raises(ValueError, match="empty number list not allowed"):
        build_sparse_table([])

def test_build_sparse_table_single_element():
    """Tests build_sparse_table with a single element."""
    number_list = [42]
    # log2(1) + 1 = 1. Row 0: [42]. Loop for j=1 does not run as 1 << 1 > 1.
    expected = [
        [42]
    ]
    result = build_sparse_table(number_list)
    assert result == expected

def test_build_sparse_table_power_of_two_length():
    """Tests build_sparse_table with a list length that is a power of two (e.g., 4)."""
    number_list = [10, 20, 30, 40]
    # length=4, log2(4)=2. row = 3.
    # j=0: [10, 20, 30, 40]
    # j=1 (size 2): min(10, 20)=10, min(20, 30)=20, min(30, 40)=30 -> [10, 20, 30]
    # j=2 (size 4): min(10, 20)=10 -> [10]
    expected = [
        [10, 20, 30, 40],
        [10, 20, 30],
        [10]
    ]
    result = build_sparse_table(number_list)
    assert result == expected

def test_query_standard_case_from_long_list():
    """Tests query on the long list example."""
    st = build_sparse_table([8, 1, 0, 3, 4, 9, 3])
    # Expected: query(st, 0, 4) -> 0
    assert query(st, 0, 4) == 0

def test_query_standard_case_from_long_list_second_range():
    """Tests query on the long list example for a different range."""
    st = build_sparse_table([8, 1, 0, 3, 4, 9, 3])
    # Expected: query(st, 4, 6) -> 3
    assert query(st, 4, 6) == 3

def test_query_single_element_query():
    """Tests query where left_bound equals right_bound."""
    st = build_sparse_table([3, 1, 9])
    # Expected: query(st, 2, 2) -> 9
    assert query(st, 2, 2) == 9

def test_query_range_of_length_two():
    """Tests query for a range of length 2."""

# --- New tests from Iteration 2 ---
from math import log2
import pytest
from unittest.mock import patch
from source_module import build_sparse_table, query

def test_build_sparse_table_power_of_two_length():
    """
    FIX: This test targets the failing case 'test_build_sparse_table_power_of_two_length'.
    It verifies the logic when the length of the list is a power of two, ensuring
    the loop termination and indexing are correct.
    """
    # Input list of length 4 (2^2)
    number_list = [10, 20, 30, 40]
    expected = [
        [10, 20, 30, 40],  # j=0
        [10, 20, 30, 30],  # j=1 (min(10, 20), min(30, 40))
        [10, 30]           # j=2 (min(10, 30), min(20, 40)) -> Wait, let's trace the code logic for j=2
    ]
    
    # Manual trace for [10, 20, 30, 40], length=4. row = log2(4) + 1 = 3.
    # j=0: [10, 20, 30, 40]
    # j=1 (1<<1=2):
    #   i=0: sparse_table[1][0] = min(ST[0][1], ST[0][0]) = min(20, 10) = 10
    #   i=1: sparse_table[1][1] = min(ST[0][2], ST[0][1]) = min(30, 20) = 20
    #   i=2: sparse_table[1][2] = min(ST[0][3], ST[0][2]) = min(40, 30) = 30
    #   i=3: loop stops as (3 + 2 - 1) = 4, which is not < 4. Wait, (i + (1 << j) - 1) < length
    #     i=2: (2 + 2 - 1) = 3 < 4. sparse_table[1][2] = min(ST[0][3], ST[0][2]) = min(40, 30) = 30. i becomes 3.
    #     i=3: (3 + 2 - 1) = 4. 4 < 4 is False. Loop stops.
    #   Row 1: [10, 20, 30, 0] (The last element remains 0 from initialization if the loop condition is strict)
    
    # Re-reading the loop condition: while (i + (1 << j) - 1) < length:
    # j=1 (2^1=2):
    # i=0: (0+1) < 4. ST[1][0] = min(ST[0][1], ST[0][0]) = min(20, 10) = 10. i=1.
    # i=1: (1+1) < 4. ST[1][1] = min(ST[0][2], ST[0][1]) = min(30, 20) = 20. i=2.
    # i=2: (2+1) < 4. ST[1][2] = min(ST[0][3], ST[0][2]) = min(40, 30) = 30. i=3.
    # i=3: (3+1) < 4 is False. Loop ends.
    # Row 1: [10, 20, 30, 0] (Index 3 is 0)
    
    # j=2 (2^2=4):
    # i=0: (0+3) < 4. ST[2][0] = min(ST[1][2], ST[1][0]) = min(30, 10) = 10. i=1.
    # i=1: (1+3) < 4 is False. Loop ends.
    # Row 2: [10,