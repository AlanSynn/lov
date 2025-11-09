# lov/geo.py
# Lines: ~40
# Public API: ensure_crs, to_crs
# Deps In: 0 (called by notebooks/preprocessing modules)
# Deps Out: 1 (geopandas)
# Coupling: Low (utility module, no domain logic)
# Cohesion: Utility (CRS operations only)
# Owner: Alan Synn
# Last Updated: 2025-11-08

"""
Geospatial utility functions for CRS handling and transformations.

This module provides thin wrappers around geopandas CRS operations
to handle common edge cases (missing CRS, idempotent transforms).
"""

import geopandas as gpd


def ensure_crs(gdf: gpd.GeoDataFrame, crs: str) -> gpd.GeoDataFrame:
    """
    Ensure a GeoDataFrame has a CRS, setting it if missing.

    Args:
        gdf: Input GeoDataFrame
        crs: Target CRS (e.g., "EPSG:4326")

    Returns:
        GeoDataFrame with CRS set

    Example:
        >>> gdf = gpd.GeoDataFrame(...)
        >>> gdf = ensure_crs(gdf, "EPSG:4326")
    """
    if gdf.crs is None:
        return gdf.set_crs(crs)
    return gdf


def to_crs(gdf: gpd.GeoDataFrame, crs: str) -> gpd.GeoDataFrame:
    """
    Transform GeoDataFrame to target CRS (idempotent if already in target).

    Handles missing CRS by calling ensure_crs first.

    Args:
        gdf: Input GeoDataFrame
        crs: Target CRS (e.g., "EPSG:32652" for UTM Zone 52N)

    Returns:
        GeoDataFrame in target CRS

    Example:
        >>> gdf_wgs84 = to_crs(gdf, "EPSG:4326")
        >>> gdf_utm = to_crs(gdf, "EPSG:32652")
    """
    gdf = ensure_crs(gdf, crs)
    if str(gdf.crs) == str(crs):
        return gdf
    return gdf.to_crs(crs)
