# lov/features.py
# Lines: ~60
# Public API: calculate_density
# Deps In: 0
# Deps Out: 1 (geopandas)
# Coupling: Low
# Cohesion: Feature (feature engineering)
# Owner: Alan Synn
# Last Updated: 2025-11-09

"""
Feature engineering utilities.

This module contains functions for deriving new features from geospatial data.
All functions follow the pattern: input GeoDataFrame → output GeoDataFrame with new columns.

Example workflow:
    1. Prototype in notebook to test ideas
    2. Move working code here as a function
    3. Reuse across multiple notebooks
"""

import geopandas as gpd


def calculate_density(
    gdf: gpd.GeoDataFrame,
    population_col: str,
    area_col: str = "area_km2",
    density_col: str = "density",
) -> gpd.GeoDataFrame:
    """
    Calculate population density from GeoDataFrame.

    Args:
        gdf: Input GeoDataFrame with population data
        population_col: Column name containing population counts
        area_col: Column name for area (will be created if missing)
        density_col: Column name for density output

    Returns:
        GeoDataFrame with density column added

    Example:
        >>> from lov import io, features
        >>> gdf = io.read_vector("districts.geojson")
        >>> gdf = features.calculate_density(gdf, 'population')
        >>> print(gdf[['name', 'density']].head())
    """
    result = gdf.copy()

    # Calculate area if not present (convert m^2 to km^2)
    if area_col not in result.columns:
        result[area_col] = result.geometry.area / 1_000_000

    # Calculate density (people per km^2)
    result[density_col] = result[population_col] / result[area_col]

    return result


# Add more feature engineering functions as needed:
# - compute_accessibility_index()
# - extract_land_use_mix()
# - derive_network_metrics()
# - calculate_spatial_autocorrelation()
