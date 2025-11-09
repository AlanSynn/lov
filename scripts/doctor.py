#!/usr/bin/env python3
"""
Project health check script.

Verifies:
- Python version
- Required packages installed
- Data directories exist
- Environment variables loaded
- lov package imports work

Usage:
    uv run python scripts/doctor.py
"""

import importlib
import os
import sys
from pathlib import Path


def check_python_version():
    """Check Python version is 3.11+"""
    print("=== Python Version ===")
    version = sys.version_info
    print(f"Python {version.major}.{version.minor}.{version.micro}")

    if version.major < 3 or (version.major == 3 and version.minor < 11):
        print("⚠️  Warning: Python 3.11+ recommended")
        return False
    else:
        print("✓ Python version OK")
        return True


def check_dependencies():
    """Check core dependencies are installed"""
    print("\n=== Dependencies ===")
    required = [
        "pandas",
        "geopandas",
        "shapely",
        "pyproj",
        "folium",
        "plotly",
        "jupyter",
        "dotenv",
    ]

    all_ok = True
    for dep in required:
        try:
            mod = importlib.import_module("dotenv" if dep == "dotenv" else dep)
            version = getattr(mod, "__version__", "unknown")
            print(f"✓ {dep}: {version}")
        except ImportError:
            print(f"✗ {dep}: NOT INSTALLED")
            all_ok = False

    return all_ok


def check_lov_package():
    """Check lov package imports"""
    print("\n=== lov Package ===")
    try:
        # Add project root to path
        project_root = Path(__file__).parent.parent
        if str(project_root) not in sys.path:
            sys.path.insert(0, str(project_root))

        import lov
        import lov.geo  # noqa: F401
        import lov.io  # noqa: F401
        import lov.viz  # noqa: F401

        print(f"✓ lov version: {lov.__version__}")
        print(f"✓ Modules: {', '.join(lov.__all__)}")
        return True
    except ImportError as e:
        print(f"✗ lov package import failed: {e}")
        print("  Run: uv sync")
        return False


def check_data_directories():
    """Check data directory structure exists"""
    print("\n=== Data Directories ===")
    project_root = Path(__file__).parent.parent
    data_dir = project_root / "data"
    subdirs = ["raw", "interim", "processed", "outputs"]

    all_ok = True
    for subdir in subdirs:
        path = data_dir / subdir
        if path.exists():
            print(f"✓ data/{subdir}/")
        else:
            print(f"✗ data/{subdir}/ (missing)")
            all_ok = False

    if not all_ok:
        print("\n  Fix: mkdir -p data/{raw,interim,processed,outputs}")

    return all_ok


def check_environment():
    """Check environment variables"""
    print("\n=== Environment Variables ===")
    project_root = Path(__file__).parent.parent
    env_file = project_root / ".env"

    if not env_file.exists():
        print("⚠️  .env file not found")
        print("  Create from template: cp .env.example .env")
        return False

    # Load .env
    try:
        from dotenv import load_dotenv

        load_dotenv(env_file)

        city = os.getenv("CITY")
        crs = os.getenv("DEFAULT_CRS")

        if city:
            print(f"✓ CITY: {city}")
        else:
            print("⚠️  CITY not set in .env")

        if crs:
            print(f"✓ DEFAULT_CRS: {crs}")
        else:
            print("⚠️  DEFAULT_CRS not set in .env")

        return bool(city and crs)
    except Exception as e:
        print(f"✗ Error loading .env: {e}")
        return False


def main():
    """Run all health checks"""
    print("lov Project Health Check")
    print("=" * 50)

    results = {
        "Python Version": check_python_version(),
        "Dependencies": check_dependencies(),
        "lov Package": check_lov_package(),
        "Data Directories": check_data_directories(),
        "Environment": check_environment(),
    }

    print("\n" + "=" * 50)
    print("Summary:")
    all_ok = True
    for check, status in results.items():
        symbol = "✓" if status else "✗"
        print(f"  {symbol} {check}")
        if not status:
            all_ok = False

    if all_ok:
        print("\n✅ All checks passed! Environment is ready.")
        sys.exit(0)
    else:
        print("\n⚠️  Some checks failed. Review output above for details.")
        sys.exit(1)


if __name__ == "__main__":
    main()
