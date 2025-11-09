# lov/viz.py
# Lines: ~80
# Public API: plot_map, save_html
# Deps In: 0 (called by notebooks)
# Deps Out: 3 (folium, plotly, geopandas)
# Coupling: Low (visualization adapter)
# Cohesion: Utility (visualization only)
# Owner: Alan Synn
# Last Updated: 2025-11-08

"""
Visualization utilities for interactive maps and charts.

Provides helpers for creating Folium maps and Plotly charts,
with unified HTML export interface.
"""

from pathlib import Path

import folium
import geopandas as gpd
import plotly.express as px


def plot_map(
    gdf: gpd.GeoDataFrame, *, tiles: str = "OpenStreetMap", zoom_start: int = 10
) -> folium.Map:
    """
    Create interactive Folium map with GeoDataFrame overlay.

    Args:
        gdf: GeoDataFrame to display (must have valid CRS)
        tiles: Basemap tiles (default: "OpenStreetMap")
               Options: "CartoDB positron", "CartoDB dark_matter",
                        "Stamen Terrain", "Stamen Toner"
        zoom_start: Initial zoom level (default: 10)

    Returns:
        Folium Map object (display in notebook or save to HTML)

    Example:
        >>> m = plot_map(gdf, tiles="CartoDB positron")
        >>> m  # Display in notebook
        >>> save_html(m, "data/outputs/map.html")
    """
    # Create base map
    m = folium.Map(tiles=tiles, zoom_start=zoom_start)

    # Add GeoJSON layer
    try:
        # Convert to WGS84 for web display if needed
        if gdf.crs and str(gdf.crs) != "EPSG:4326":
            gdf = gdf.to_crs("EPSG:4326")

        folium.GeoJson(
            gdf.to_json(),
            name="Data Layer",
            tooltip=folium.GeoJsonTooltip(fields=list(gdf.columns[:5])),
        ).add_to(m)

        # Fit bounds to data
        bounds = gdf.total_bounds  # [minx, miny, maxx, maxy]
        m.fit_bounds([[bounds[1], bounds[0]], [bounds[3], bounds[2]]])
    except Exception as e:
        # Graceful fallback if GeoJSON conversion fails
        print(f"Warning: Could not add GeoJSON layer: {e}")

    return m


def save_html(obj, path: str | Path) -> None:
    """
    Save Folium map or Plotly figure to HTML file.

    Unified interface for exporting interactive visualizations.

    Args:
        obj: Folium Map or Plotly Figure
        path: Output path for HTML file

    Example:
        >>> # Folium map
        >>> m = plot_map(gdf)
        >>> save_html(m, "data/outputs/map.html")
        >>>
        >>> # Plotly chart
        >>> fig = px.bar(df, x="district", y="population")
        >>> save_html(fig, "data/outputs/chart.html")
    """
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)

    # Handle Folium maps
    if hasattr(obj, "save"):
        obj.save(str(p))
    # Handle Plotly figures
    elif hasattr(obj, "write_html"):
        obj.write_html(str(p))
    # Handle objects with to_html (legacy)
    elif hasattr(obj, "to_html"):
        with open(p, "w", encoding="utf-8") as f:
            f.write(obj.to_html())
    else:
        # Try treating as Plotly-compatible object
        try:
            fig = px.Figure(obj)
            fig.write_html(str(p))
        except Exception as e:
            raise TypeError(
                f"Object type {type(obj)} not supported. "
                "Expected Folium Map or Plotly Figure."
            ) from e
