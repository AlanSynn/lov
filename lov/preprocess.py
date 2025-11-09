# lov/preprocess.py
# Lines: ~30
# Public API: (placeholder for future preprocessing functions)
# Deps In: 0
# Deps Out: 1 (geopandas)
# Coupling: Low
# Cohesion: Feature (data cleaning/preparation)
# Owner: Alan Synn
# Last Updated: 2025-11-08

"""
Data preprocessing utilities.

Placeholder module for data cleaning, normalization, and preparation functions.
Add domain-specific preprocessing logic here as needed.
"""

import geopandas as gpd


def remove_invalid_geometries(gdf: gpd.GeoDataFrame) -> gpd.GeoDataFrame:
    """
    Remove features with invalid geometries.

    Args:
        gdf: Input GeoDataFrame

    Returns:
        GeoDataFrame with only valid geometries
    """
    return gdf[gdf.is_valid].copy()


# Add more preprocessing functions as needed:
# - clean_column_names()
# - normalize_attributes()
# - merge_small_polygons()
# - simplify_geometries()
