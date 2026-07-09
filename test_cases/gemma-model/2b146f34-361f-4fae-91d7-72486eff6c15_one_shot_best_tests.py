import pytest
from source_module import archimedes_principle

def test_archimedes_principle_normal_case_default_gravity():
    """Tests the buoyant force calculation with standard positive inputs and default gravity."""
    # Known correct value: archimedes_principle(fluid_density=500, volume=4, gravity=9.8) -> 19600.0
    expected_force = 19600.0
    result = archimedes_principle(fluid_density=500, volume=4)
    assert result == expected_force

def test_archimedes_principle_known_value_1():
    """Tests the buoyant force calculation matching a documented example."""
    # Known correct value: archimedes_principle(fluid_density=997, volume=0.5, gravity=9.8) -> 4885.3
    expected_force = 4885.3
    result = archimedes_principle(fluid_density=997, volume=0.5)
    assert result == expected_force

def test_archimedes_principle_known_value_2():
    """Tests the buoyant force calculation matching another documented example."""
    # Known correct value: archimedes_principle(fluid_density=997, volume=0.7) -> 6844.061035
    expected_force = 6844.061035
    result = archimedes_principle(fluid_density=997, volume=0.7)
    assert result == expected_force

def test_archimedes_principle_zero_gravity():
    """Tests the case where gravity is zero, resulting in zero buoyant force."""
    # Known correct value: archimedes_principle(fluid_density=997, volume=0.7, gravity=0) -> 0.0
    result = archimedes_principle(fluid_density=997, volume=0.7, gravity=0)
    assert result == 0.0

def test_archimedes_principle_negative_gravity_raises_error():
    """Tests that a negative gravity value raises a ValueError."""
    with pytest.raises(ValueError, match="Impossible gravity"):
        archimedes_principle(fluid_density=997, volume=0.7, gravity=-9.8)

def test_archimedes_principle_zero_fluid_density_raises_error():
    """Tests that zero fluid density raises a ValueError."""
    with pytest.raises(ValueError, match="Impossible fluid density"):
        archimedes_principle(fluid_density=0, volume=0.7)

def test_archimedes_principle_negative_fluid_density_raises_error():
    """Tests that negative fluid density raises a ValueError."""
    with pytest.raises(ValueError, match="Impossible fluid density"):
        archimedes_principle(fluid_density=-10, volume=0.7)

def test_archimedes_principle_zero_volume_raises_error():
    """Tests that zero volume raises a ValueError."""
    with pytest.raises(ValueError, match="Impossible object volume"):
        archimedes_principle(fluid_density=997, volume=0)

def test_archimedes_principle_negative_volume_raises_error():
    """Tests that negative volume raises a ValueError."""
    with pytest.raises(ValueError, match="Impossible object volume"):
        archimedes_principle(fluid_density=997, volume=-0.7)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import archimedes_principle

def test_archimedes_principle_doc_test_1():
    """
    Test case derived directly from the first doctest example:
    archimedes_principle(fluid_density=500, volume=4, gravity=9.8) == 19600.0
    """
    result = archimedes_principle(fluid_density=500, volume=4, gravity=9.8)
    assert result == 19600.0

def test_archimedes_principle_doc_test_2():
    """
    Test case derived directly from the second doctest example:
    archimedes_principle(fluid_density=997, volume=0.5, gravity=9.8) == 4885.3
    """
    result = archimedes_principle(fluid_density=997, volume=0.5, gravity=9.8)
    assert result == 4885.3

def test_archimedes_principle_doc_test_3_volume_only():
    """
    Test case derived directly from the third doctest example, where gravity defaults to g (9.80665).
    archimedes_principle(fluid_density=997, volume=0.7) == 6844.061035
    """
    # We use the default gravity (g = 9.80665) as specified by the doctest context.
    result = archimedes_principle(fluid_density=997, volume=0.7)
    assert result == 6844.061035

def test_archimedes_principle_zero_gravity_returns_zero():
    """
    Test case derived directly from the doctest example:
    archimedes_principle(fluid_density=997, volume=0.7, gravity=0) == 0.0
    """
    result = archimedes_principle(fluid_density=997, volume=0.7, gravity=0)
    assert result == 0.0

def test_archimedes_principle_negative_volume_raises_value_error():
    """
    Test case derived from the doctest example:
    archimedes_principle(fluid_density=997, volume=-0.7) should raise ValueError("Impossible object volume")
    """
    with pytest.raises(ValueError, match="Impossible object volume"):
        archimedes_principle(fluid_density=997, volume=-0.7)

def test_archimedes_principle_zero_fluid_density_raises_value_error():
    """
    Test case derived from the doctest example:
    archimedes_principle(fluid_density=0, volume=0.7) should raise ValueError("Impossible fluid density")
    """
    with pytest.raises(ValueError, match="Impossible fluid density"):
        archimedes_principle(fluid_density=0, volume=0.7)

def test_archimedes_principle_negative_fluid_density_raises_value_error():
    """
    Test case derived from the doctest example:
    archimedes_principle(fluid_density=-10, volume=1, gravity=9.8) should raise ValueError("Impossible fluid density")
    """
    with pytest.raises(ValueError, match="Impossible fluid density"):
        archimedes_principle(fluid_density=-10, volume=1, gravity=9.8)

def test_archimedes_principle_negative_gravity_raises_value_error():
    """
    Test case derived from the doctest example:
    archimedes_principle(fluid_density=997, volume=0.7, gravity=-9.8) should raise ValueError("Impossible gravity")
    """
    with pytest.raises(ValueError, match="Impossible gravity"):
        archimedes_principle(fluid_density=997, volume=0.7, gravity=-9.8)