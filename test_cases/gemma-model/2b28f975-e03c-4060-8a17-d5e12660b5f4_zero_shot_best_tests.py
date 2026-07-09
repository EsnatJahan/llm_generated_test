import pytest
from source_module import CoordinateCompressor

def test_init_and_compression_mapping():
    """
    Tests the __init__ method to ensure correct sorting, coordinate mapping,
    and reverse map initialization based on the doctest example.
    """
    arr = [100, 10, 52, 83]
    cc = CoordinateCompressor(arr)

    # Check if the internal sorted array is correct
    assert cc.arr == [10, 52, 83, 100]
    assert cc.n == 4

    # Check coordinate_map based on sorted order: 10->0, 52->1, 83->2, 100->3
    assert cc.coordinate_map == {10: 0, 52: 1, 83: 2, 100: 3}

    # Check reverse_map based on sorted order: reverse_map[0]=10, reverse_map[1]=52, reverse_map[2]=83, reverse_map[3]=100
    assert cc.reverse_map == [10, 52, 83, 100]

def test_compress_coordinates_logic():
    """
    Tests the compress_coordinates method by initializing the class and
    verifying the internal state matches the expected mapping.
    """
    arr = [100, 10, 52, 83]
    cc = CoordinateCompressor(arr)

    # Verify specific mappings mentioned in doctests
    assert cc.coordinate_map[83] == 2
    assert cc.reverse_map[2] == 83

    # Verify another mapping
    assert cc.coordinate_map[100] == 3

    # Verify that values not in the original list raise KeyError if accessed directly (as per doctest implication)
    with pytest.raises(KeyError):
        _ = cc.coordinate_map[80]

def test_compress_single_value_found():
    """
    Tests the compress method when the input value exists in the original list.
    """
    arr = [100, 10, 52, 83]
    cc = CoordinateCompressor(arr)

    # Expected: 100 maps to 3
    compressed_value = cc.compress(100)
    assert compressed_value == 3

    # Expected: 52 maps to 1
    compressed_value_52 = cc.compress(52)
    assert compressed_value_52 == 1

    # Expected: 10 maps to 0
    compressed_value_10 = cc.compress(10)
    assert compressed_value_10 == 0

def test_compress_single_value_not_found():
    """
    Tests the compress method when the input value does not exist in the original list,
    expecting a return value of -1.
    """
    arr = [100, 10, 52, 83]
    cc = CoordinateCompressor(arr)

    # Expected: 7 is not in the list
    compressed_value = cc.compress(7)
    assert compressed_value == -1

    # Test with a float not in the list
    compressed_value_float = cc.compress(99.9)
    assert compressed_value_float == -1

def test_decompress_valid_coordinate():
    """
    Tests the decompress method with a valid compressed coordinate.
    """
    arr = [100, 10, 52, 83]
    cc = CoordinateCompressor(arr)

    # Expected: Coordinate 0 maps back to 10 (since 10 was the smallest element)
    decompressed_value = cc.decompress(0)
    assert decompressed_value == 10

    # Expected: Coordinate 1 maps back to 52
    decompressed_value_1 = cc.decompress(1)
    assert decompressed_value_1 == 52

    # Expected: Coordinate 2 maps back to 83
    decompressed_value_2 = cc.decompress(2)
    assert decompressed_value_2 == 83

    # Expected: Coordinate 3 maps back to 100
    decompressed_value_3 = cc.decompress(3)