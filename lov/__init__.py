"""
lov: Simple notebook-first urban planning framework.

Modules:
    io: File I/O utilities for vector/raster data
    geo: Geospatial operations (CRS, transforms)
    viz: Visualization helpers (Folium, Plotly)
    preprocess: Data cleaning and preparation
    features: Feature engineering utilities
    model: Analysis and modeling functions
"""

__version__ = "0.1.0"

from . import features, geo, io, viz

__all__ = ["geo", "io", "viz", "features"]
