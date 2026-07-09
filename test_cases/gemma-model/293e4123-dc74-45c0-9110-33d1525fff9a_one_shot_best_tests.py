import pytest
from source_module import wrapper

def test_wrapper_with_known_prediction():
    """
    Tests the wrapper function with the specific prediction Y derived from the MLPClassifier example.
    The expected output is derived from the known correct value: [0, 0, 1].
    """
    # Based on the provided context:
    # X = [[0.0, 0.0], [1.0, 1.0], [1.0, 0.0], [0.0, 1.0]]
    # y = [0, 1, 0, 0]
    # clf.fit(X, y)
    # test = [[0.0, 0.0], [0.0, 1.0], [1.0, 1.0]]
    # Y = clf.predict(test) -> This Y is used to test wrapper
    
    # Since we cannot run the sklearn part, we rely on the documented expected output for wrapper(Y)
    # where Y is the result of clf.predict(test)
    
    # We must simulate the input Y that leads to the documented output [0, 0, 1]
    # If wrapper(Y) results in [0, 0, 1], then Y must have had 3 elements.
    
    # We construct a test case where the input Y is exactly what is needed to yield the known result.
    Y_input = [0, 0, 1]
    expected_output = [0, 0, 1]
    assert wrapper(Y_input) == expected_output

def test_wrapper_with_all_zero_predictions():
    """
    Tests the wrapper function when the input predictions consist only of zeros.
    """
    Y_input = [0, 0, 0, 0]
    expected_output = [0, 0, 0, 0]
    assert wrapper(Y_input) == expected_output

def test_wrapper_with_all_one_predictions():
    """
    Tests the wrapper function when the input predictions consist only of ones.
    """
    Y_input = [1, 1, 1]
    expected_output = [1, 1, 1]
    assert wrapper(Y_input) == expected_output

def test_wrapper_with_mixed_predictions():
    """
    Tests the wrapper function with a mix of 0s and 1s.
    """
    Y_input = [0, 1, 0, 1, 0]
    expected_output = [0, 1, 0, 1, 0]
    assert wrapper(Y_input) == expected_output

def test_wrapper_with_negative_predictions():
    """
    Tests the wrapper function with negative integer predictions, ensuring they are preserved.
    """
    Y_input = [-1, 0, -1]
    expected_output = [-1, 0, -1]
    assert wrapper(Y_input) == expected_output

def test_wrapper_with_empty_list():
    """
    Tests the wrapper function with an empty list input.
    """
    Y_input = []
    expected_output = []
    assert wrapper(Y_input) == expected_output