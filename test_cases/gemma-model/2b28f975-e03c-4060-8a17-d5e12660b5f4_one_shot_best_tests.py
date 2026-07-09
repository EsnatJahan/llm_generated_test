import pytest
from source_module import CoordinateCompressor

def test_init_and_compression_mapping():
    """
    Tests the __init__ method to ensure correct sorting, coordinate mapping,
    and reverse map initialization based on the example provided in docstrings.
    """
    arr = [100, 10, 52, 83]
    cc = CoordinateCompressor(arr)

    # Check internal state derived from docstrings/logic
    # Sorted arr should be [10, 52, 83, 100]
    # Coordinate map should be: {10: 0, 52: 1, 83: 2, 100: 3}
    # Reverse map should be: [10, 52, 83, 100]
    
    assert cc.n == 4
    assert len(cc.coordinate_map) == 4
    assert cc.coordinate_map[100] == 3
    assert cc.coordinate_map[52] == 1
    assert cc.coordinate_map[83] == 2
    
    assert cc.reverse_map[2] == 83
    assert cc.reverse_map[0] == 10
    assert cc.reverse_map[3] == 100

def test_compress_method_found_value():
    """
    Tests the compress method when the input value exists in the original list.
    """
    arr = [100, 10, 52, 83]
    cc = CoordinateCompressor(arr)

    # Based on docstring: cc.compress(100) -> 3
    assert cc.compress(100) == 3

    # Based on docstring: cc.compress(52) -> 1
    assert cc.compress(52) == 1
    
    # Test another value
    assert cc.compress(83) == 2

def test_compress_method_not_found_value():
    """
    Tests the compress method when the input value is not in the original list,
    expecting it to return -1.
    """
    arr = [100, 10, 52, 83]
    cc = CoordinateCompressor(arr)

    # Based on docstring: cc.compress(7) -> -1
    assert cc.compress(7) == -1
    assert cc.compress(999) == -1

def test_decompress_method_valid_coordinate():
    """
    Tests the decompress method with a valid compressed coordinate.
    """
    arr = [100, 10, 52, 83]
    cc = CoordinateCompressor(arr)

    # Based on docstring: cc.decompress(1) -> 52
    assert cc.decompress(1) == 52
    
    # Test another coordinate
    assert cc.decompress(2) == 83
    assert cc.decompress(3) == 100

def test_decompress_method_out_of_bounds_low():
    """
    Tests the decompress method when the compressed coordinate is less than 0.
    Should return -1 based on implementation logic (0 <= num < len(self.reverse_map)).
    """
    arr = [100, 10, 52, 83]
    cc = CoordinateCompressor(arr)
    
    # Test coordinate -1
    assert cc.decompress(-1) == -1

def test_decompress_method_out_of_bounds_high():
    """
    Tests the decompress method when the compressed coordinate is out of range (too high).
    Should return -1 based on implementation logic.
    """
    arr = [100, 10, 52, 83]
    cc = CoordinateCompressor(arr)
    
    # The size of reverse_map is 4 (indices 0, 1, 2, 3). Index 4 is out of bounds.
    assert cc.decompress(4) == -1
    assert cc.decompress(100) == -1