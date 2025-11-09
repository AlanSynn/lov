# lov/io.py
# Lines: ~60
# Public API: read_vector, save_vector
# Deps In: 0 (called by notebooks)
# Deps Out: 2 (geopandas, pathlib)
# Coupling: Low (file I/O adapter)
# Cohesion: Utility (file operations only)
# Owner: Alan Synn
# Last Updated: 2025-11-08

"""
File I/O utilities for geospatial vector data.

Provides simple wrappers around geopandas read/write operations
with automatic path handling and directory creation.

Supported formats:
    - GeoJSON (.geojson, .json)
    - Shapefile (.shp)
    - GeoPackage (.gpkg)
    - Any format supported by Fiona/OGR
"""

from pathlib import Path

import geopandas as gpd

# Default data directory structure
DATA = Path("data")
RAW = DATA / "raw"
INTERIM = DATA / "interim"
PROCESSED = DATA / "processed"
OUTPUTS = DATA / "outputs"


def read_vector(path: str | Path) -> gpd.GeoDataFrame:
    """
    Read vector file into GeoDataFrame.

    Args:
        path: Path to vector file (GeoJSON, Shapefile, GPKG, etc.)

    Returns:
        GeoDataFrame with loaded features

    Raises:
        FileNotFoundError: If file doesn't exist

    Example:
        >>> gdf = read_vector("data/raw/districts.geojson")
        >>> gdf = read_vector(Path("data/processed/roads.gpkg"))
    """
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"File not found: {p}")
    return gpd.read_file(p)


def save_vector(gdf: gpd.GeoDataFrame, path: str | Path, **kwargs) -> None:
    """
    Save GeoDataFrame to file (auto-creates parent directories).

    Args:
        gdf: GeoDataFrame to save
        path: Output path (format inferred from extension)
        **kwargs: Additional arguments passed to gdf.to_file()

    Example:
        >>> save_vector(gdf, "data/processed/clean.geojson")
        >>> save_vector(gdf, "data/outputs/result.gpkg", driver="GPKG")
    """
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    gdf.to_file(p, **kwargs)
