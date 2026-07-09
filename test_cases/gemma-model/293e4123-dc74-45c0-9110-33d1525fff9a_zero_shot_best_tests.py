import pytest
from source_module import wrapper

def test_wrapper_with_known_y():
    """
    Tests the wrapper function with the specific Y derived from the source code's setup.
    Based on the doctest, the expected output is [0, 0, 1].
    """
    # Setup based on the source code execution:
    # X = [[0.0, 0.0], [1.0, 1.0], [1.0, 0.0], [0.0, 1.0]]
    # y = [0, 1, 0, 0]
    # clf.fit(X, y)
    # test = [[0.0, 0.0], [0.0, 1.0], [1.0, 1.0]]
    # Y = clf.predict(test)
    # The expected result for [int(x) for x in wrapper(Y)] is [0, 0, 1].

    # Since we cannot re-run the entire training process deterministically without
    # access to the exact sklearn version/environment, we rely on the known
    # outcome derived from the provided context.
    expected_output = [0, 0, 1]
    
    # We need to simulate the input Y that leads to the expected output.
    # Since we cannot access clf or Y directly, we test the wrapper function
    # with the expected input type (a list of numpy-like predictions).
    
    # We assume Y is a list of numerical predictions (e.g., numpy array converted to list)
    Y_input = [0, 0, 1]
    result = wrapper(Y_input)
    assert result == expected_output

def test_wrapper_with_all_zeros():
    """
    Tests the wrapper function when the input predictions are all zeros.
    """
    Y_input = [0, 0, 0, 0]
    expected_output = [0, 0, 0, 0]
    result = wrapper(Y_input)
    assert result == expected_output

def test_wrapper_with_all_ones():
    """
    Tests the wrapper function when the input predictions are all ones.
    """
    Y_input = [1, 1, 1]
    expected_output = [1, 1, 1]
    result = wrapper(Y_input)
    assert result == expected_output

def test_wrapper_with_mixed_values():
    """
    Tests the wrapper function with a mix of 0s and 1s in the input predictions.
    """
    Y_input = [0, 1, 0, 1]
    expected_output = [0, 1, 0, 1]
    result = wrapper(Y_input)
    assert result == expected_output

def test_wrapper_with_negative_values():
    """
    Tests the wrapper function with negative values in the input predictions,
    ensuring the list comprehension handles them correctly (casting to int).
    """
    Y_input = [-1, 0, 1, -1]
    # int(-1) is -1, int(0) is 0, int(1) is 1
    expected_output = [-1, 0, 1, -1]
    result = wrapper(Y_input)
    assert result == expected_output

def test_wrapper_with_float_predictions():
    """
    Tests the wrapper function with float predictions, ensuring they are cast to int.
    """
    Y_input = [0.0, 1.0, 0.99, 1.01]
    # int(0.0) -> 0, int(1.0) -> 1, int(0.99) -> 0, int(1.01) -> 1
    expected_output = [0, 1, 0, 1]
    result = wrapper(Y_input)
    assert result == expected_output