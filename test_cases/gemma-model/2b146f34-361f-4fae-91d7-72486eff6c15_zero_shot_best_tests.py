import pytest
from source_module import archimedes_principle

def test_archimedes_principle_normal_case_1():
    """Test the buoyant force calculation with standard positive inputs."""
    # Based on doctest: archimedes_principle(fluid_density=500, volume=4, gravity=9.8) == 19600.0
    expected_force = 19600.0
    result = archimedes_principle(fluid_density=500, volume=4, gravity=9.8)
    assert result == expected_force

def test_archimedes_principle_normal_case_2():
    """Test the buoyant force calculation with different density and volume."""
    # Based on doctest: archimedes_principle(fluid_density=997, volume=0.5, gravity=9.8) == 4885.3
    expected_force = 4885.3
    result = archimedes_principle(fluid_density=997, volume=0.5, gravity=9.8)
    assert result == expected_force

def test_archimedes_principle_normal_case_3_default_gravity():
    """Test calculation where gravity is omitted (should default to g)."""
    # Based on doctest: archimedes_principle(fluid_density=997, volume=0.7) == 6844.061035
    expected_force = 6844.061035
    result = archimedes_principle(fluid_density=997, volume=0.7)
    assert result == expected_force

def test_archimedes_principle_zero_gravity():
    """Test case where gravity is zero, resulting in zero buoyant force."""
    # Based on doctest: archimedes_principle(fluid_density=997, volume=0.7, gravity=0) == 0.0
    expected_force = 0.0
    result = archimedes_principle(fluid_density=997, volume=0.7, gravity=0)
    assert result == expected_force

def test_archimedes_principle_negative_gravity_raises_error():
    """Test that a negative gravity value raises a ValueError."""
    with pytest.raises(ValueError, match="Impossible gravity"):
        archimedes_principle(fluid_density=997, volume=0.7, gravity=-9.8)

def test_archimedes_principle_zero_fluid_density_raises_error():
    """Test that zero fluid density raises a ValueError."""
    with pytest.raises(ValueError, match="Impossible fluid density"):
        archimedes_principle(fluid_density=0, volume=0.7)

def test_archimedes_principle_negative_fluid_density_raises_error():
    """Test that negative fluid density raises a ValueError."""
    with pytest.raises(ValueError, match="Impossible fluid density"):
        archimedes_principle(fluid_density=-100, volume=1.0)

def test_archimedes_principle_zero_volume_raises_error():
    """Test that zero volume raises a ValueError."""
    with pytest.raises(ValueError, match="Impossible object volume"):
        archimedes_principle(fluid_density=1000, volume=0.0)

def test_archimedes_principle_negative_volume_raises_error():
    """Test that negative volume raises a ValueError."""
    with pytest.raises(ValueError, match="Impossible object volume"):
        archimedes_principle(fluid_density=1000, volume=-0.1)