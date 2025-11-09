"""
Smoke tests for lov package.

These minimal tests verify that:
1. All lov submodules import correctly
2. Data directory structure exists
3. Core functions are callable

Run:
    uv run pytest
    uv run pytest -v
"""

from pathlib import Path


def test_smoke_imports():
    """Verify all lov submodules import correctly."""
    import lov
    import lov.features
    import lov.geo
    import lov.io
    import lov.model
    import lov.preprocess
    import lov.viz

    assert lov.__version__ == "0.1.0"


def test_data_directories_exist():
    """Verify data directory structure exists."""
    project_root = Path(__file__).parent.parent
    data_dir = project_root / "data"

    assert data_dir.exists(), "data/ directory missing"
    assert (data_dir / "raw").exists(), "data/raw/ directory missing"
    assert (data_dir / "interim").exists(), "data/interim/ directory missing"
    assert (data_dir / "processed").exists(), "data/processed/ directory missing"
    assert (data_dir / "outputs").exists(), "data/outputs/ directory missing"


def test_geo_functions_callable():
    """Verify geo module functions are callable."""
    from lov.geo import ensure_crs, to_crs

    assert callable(ensure_crs)
    assert callable(to_crs)


def test_io_functions_callable():
    """Verify io module functions are callable."""
    from lov.io import read_vector, save_vector

    assert callable(read_vector)
    assert callable(save_vector)


def test_viz_functions_callable():
    """Verify viz module functions are callable."""
    from lov.viz import plot_map, save_html

    assert callable(plot_map)
    assert callable(save_html)


def test_preprocess_functions_callable():
    """Verify preprocess module functions are callable."""
    from lov.preprocess import remove_invalid_geometries

    assert callable(remove_invalid_geometries)
