import pytest
from source_module import reynolds_number

def test_reynolds_number_doc_test_case_1():
    """Tests the reynolds_number function against the first doctest example."""
    # reynolds_number(900, 2.5, 0.05, 0.4) == 281.25
    assert reynolds_number(900, 2.5, 0.05, 0.4) == 281.25

def test_reynolds_number_doc_test_case_2():
    """Tests the reynolds_number function against the second doctest example."""
    # reynolds_number(450, 3.86, 0.078, 0.23) == 589.0695652173912
    expected = 589.0695652173912
    actual = reynolds_number(450, 3.86, 0.078, 0.23)
    assert actual == pytest.approx(expected)

def test_reynolds_number_doc_test_case_3():
    """Tests the reynolds_number function against the third doctest example."""
    # reynolds_number(234, -4.5, 0.3, 0.44) == 717.9545454545454
    expected = 717.9545454545454
    actual = reynolds_number(234, -4.5, 0.3, 0.44)
    assert actual == pytest.approx(expected)

def test_reynolds_number_with_negative_velocity():
    """Tests the calculation when velocity is negative, ensuring absolute value is used."""
    # R = (p * |V| * D) / μ
    density = 1000.0
    velocity = -5.0
    diameter = 0.1
    viscosity = 0.01
    # Expected: (1000 * 5.0 * 0.1) / 0.01 = 500 / 0.01 = 50000.0
    expected = 50000.0
    actual = reynolds_number(density, velocity, diameter, viscosity)
    assert actual == expected

def test_reynolds_number_boundary_case_zero_density():
    """Tests that a ValueError is raised when density is zero."""
    with pytest.raises(ValueError) as excinfo:
        reynolds_number(0.0, 2.0, 0.1, 0.1)
    assert "please ensure that density, diameter and viscosity are positive" in str(excinfo.value)

def test_reynolds_number_boundary_case_zero_diameter():
    """Tests that a ValueError is raised when diameter is zero."""
    with pytest.raises(ValueError) as excinfo:
        reynolds_number(1000.0, 2.0, 0.0, 0.1)
    assert "please ensure that density, diameter and viscosity are positive" in str(excinfo.value)

def test_reynolds_number_boundary_case_zero_viscosity():
    """Tests that a ValueError is raised when viscosity is zero."""
    with pytest.raises(ValueError) as excinfo:
        reynolds_number(1000.0, 2.0, 0.1, 0.0)
    assert "please ensure that density, diameter and viscosity are positive" in str(excinfo.value)

def test_reynolds_number_boundary_case_negative_density():
    """Tests that a ValueError is raised when density is negative."""
    with pytest.raises(ValueError) as excinfo:
        reynolds_number(-900.0, 2.5, 0.05, 0.4)
    assert "please ensure that density, diameter and viscosity are positive" in str(excinfo.value)

def test_reynolds_number_boundary_case_negative_diameter():
    """Tests that a ValueError is raised when diameter is negative."""